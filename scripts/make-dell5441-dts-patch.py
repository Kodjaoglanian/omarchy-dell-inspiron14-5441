#!/usr/bin/env python3
import difflib
import os
from pathlib import Path

root = Path(os.environ.get("WORKSPACE", "omarchy-dell5441"))
src = root / "analysis/headers-tree/usr/src/linux-omarchy/arch/arm64/boot/dts/qcom/x1p42100-dell-inspiron-14-plus-5441.dts"
out = root / "analysis/x1p42100-dell-inspiron-14-plus-5441.experimental.dts"
out_backlight = root / "analysis/x1p42100-dell-inspiron-14-plus-5441.backlight-only.dts"
pkg = root / "omarchy-pkgs/pkgbuilds/linux-omarchy-dtbs"
patch_backlight = pkg / "0138-arm64-dts-qcom-x1p42100-dell-inspiron-5441-Power-the-backlight.patch"
patch_av = pkg / "0139-arm64-dts-qcom-x1p42100-dell-inspiron-5441-Disable-unproven-audio-video.patch"

orig = src.read_text()


def apply_backlight(text):
    old = """\tbacklight: backlight {
\t\tcompatible = "pwm-backlight";
\t\tpwms = <&pmk8550_pwm 0 4000000>;

\t\tpinctrl-0 = <&edp_bl_pwm>;
\t\tpinctrl-names = "default";
\t};
"""
    new = """\tbacklight: backlight {
\t\tcompatible = "pwm-backlight";
\t\tpwms = <&pmk8550_pwm 0 4000000>;
\t\tenable-gpios = <&pmc8380_3_gpios 4 GPIO_ACTIVE_HIGH>;
\t\tpower-supply = <&vreg_edp_bl>;

\t\tpinctrl-0 = <&edp_bl_pmic_en>, <&edp_bl_pwm>;
\t\tpinctrl-names = "default";
\t};

\tvreg_edp_bl: regulator-edp-bl {
\t\tcompatible = "regulator-fixed";

\t\tregulator-name = "VBL9";
\t\tregulator-min-microvolt = <3600000>;
\t\tregulator-max-microvolt = <3600000>;

\t\tgpio = <&pmc8380_3_gpios 10 GPIO_ACTIVE_HIGH>;
\t\tenable-active-high;

\t\tpinctrl-0 = <&edp_bl_reg_en>;
\t\tpinctrl-names = "default";

\t\tregulator-boot-on;
\t};
"""
    if old not in text:
        raise SystemExit("backlight block not found")
    text = text.replace(old, new, 1)

    old = """&pmk8550_gpios {
\tedp_bl_pwm: edp-bl-pwm-state {
"""
    new = """&pmc8380_3_gpios {
\tedp_bl_pmic_en: edp-bl-pmic-en-state {
\t\tpins = "gpio4";
\t\tfunction = "normal";
\t\tpower-source = <1>;
\t\tinput-disable;
\t\toutput-enable;
\t};

\tedp_bl_reg_en: edp-bl-reg-en-state {
\t\tpins = "gpio10";
\t\tfunction = "normal";
\t};
};

&pmk8550_gpios {
\tedp_bl_pwm: edp-bl-pwm-state {
"""
    if old not in text:
        raise SystemExit("pmk8550 block not found")
    return text.replace(old, new, 1)


def apply_av(text):
    old = """&iris {
\tfirmware-name = "qcom/x1p42100/dell/inspiron-14-plus-5441/qcvss8380_pa.mbn";
\tstatus = "okay";
};
"""
    new = """&iris {
\tfirmware-name = "qcom/x1p42100/dell/inspiron-14-plus-5441/qcvss8380_pa.mbn";
\tstatus = "disabled";
};
"""
    if old not in text:
        raise SystemExit("iris block not found")
    text = text.replace(old, new, 1)

    old = """&swr0 {
\t/* WSA884x, Left Speaker */
"""
    new = """&sound {
\tstatus = "disabled";
};

&swr0 {
\tstatus = "disabled";
};

&swr0 {
\t/* WSA884x, Left Speaker */
"""
    if old not in text:
        raise SystemExit("swr0 block not found")
    return text.replace(old, new, 1)


def diff_text(before, after):
    return "".join(difflib.unified_diff(
        before.splitlines(keepends=True),
        after.splitlines(keepends=True),
        fromfile="a/arch/arm64/boot/dts/qcom/x1p42100-dell-inspiron-14-plus-5441.dts",
        tofile="b/arch/arm64/boot/dts/qcom/x1p42100-dell-inspiron-14-plus-5441.dts",
        n=3,
    ))


backlight = apply_backlight(orig)
combined = apply_av(backlight)
av_only = apply_av(orig)

out_backlight.write_text(backlight)
out.write_text(combined)

backlight_header = """From 0000000000000000000000000000000000000000 Mon Sep 17 00:00:00 2001
Subject: [PATCH] arm64: dts: qcom: x1p42100-dell-inspiron-5441: Power the backlight

The panel's 3.3 V rail is not the backlight supply on this Thena board.
As on the other Purwa laptops using this backlight topology, PMC8380_3
GPIO4 enables the backlight and GPIO10 enables the VBL9 3.6 V boost
regulator. Keep the 250 Hz PMK8550 PWM period described by Dell's ACPI
panel configuration.

---
"""
av_header = """From 0000000000000000000000000000000000000000 Mon Sep 17 00:00:00 2001
Subject: [PATCH] arm64: dts: qcom: x1p42100-dell-inspiron-5441: Disable unproven audio/video

The Inspiron 5441 speaker topology has not been validated on production
units, and the nearly-working community tree for this laptop disables it
after probe failures. Keep sound and the unproven Iris video decoder out
of the experimental installer while retaining ADSP and CDSP, which are
also needed for Type-C notification handling.

---
"""
patch_backlight.write_text(backlight_header + diff_text(orig, backlight))
patch_av.write_text(av_header + diff_text(orig, av_only))

print("wrote", out_backlight)
print("wrote", out)
print("wrote", patch_backlight)
print("wrote", patch_av)
print("backlight patch bytes", patch_backlight.stat().st_size)
print("av patch bytes", patch_av.stat().st_size)
