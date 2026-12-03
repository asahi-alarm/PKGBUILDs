
  Name:     avd-fw
  Version:  0.2
  Release:  1
  Summary:  Firmware for Apple/Asahi AVD video decoder V4L2 driver
  License:  MIT
  URL:      https://github.com/AsahiLinux/avd-fw
  Source:   https://github.com/AsahiLinux/avd-fw/releases/download/v0.2/avd-fw-v0.2.tar.xz

  Patch1:   0001-build-factor-out-objcopy_cmd.patch
  Patch2:   0002-build-use-int-as-type-for-pad-value.patch
  Patch3:   0003-compat-Provide-the-config-at-the-end-of-the-firmware.patch

  BuildRequires:  meson >= 1.3.0
  BuildRequires:  arm-none-eabi-gcc-cs
  BuildRequires:  arm-none-eabi-binutils-cs

  BuildArch:      noarch

  %description
  Firmware for Apple/Asahi AVD video decoder V4L2 driver while the driver
  is only in the downstream kernel and the firmware can't yet submitted to
  linux-firmware.

prepare() {

  cd './'
  rm -rf 'avd-fw-v0.2'
  tar -xf 'avd-fw-v0.2.tar.xz'
  STATUS=$?
  if [ $STATUS -ne 0 ]; then
    exit $STATUS
  fi
  cd 'avd-fw-v0.2'
  chmod -Rf a+rX,u+w,g-w,o-w .

  echo 'Cannot read 0001-build-factor-out-objcopy_cmd.patch'; exit 1;

  echo 'Cannot read 0002-build-use-int-as-type-for-pad-value.patch'; exit 1;

  echo 'Cannot read 0003-compat-Provide-the-config-at-the-end-of-the-firmware.patch'; exit 1;

}

build() {
  %meson \
    --cross-file=./arm-none-eabi-gcc.ini \
    -Dvideo-codecs=all_free \

}

package() {

  # A spec %files section (it could be that part of the next lines duplicate part of the package() function)
  _install fakeinstall/usr/lib/firmware/apple
}
