# Changelog

## 0.8.2

- Keep showing the selected five-speed fan mode when the local adapter omits `Set_FanExtend`. 0.8.1 showed it as unknown until the next cloud poll, or permanently without **Cloud sensors**.
- A recent matching cloud reading still takes precedence, and the remembered speed is dropped when the unit reports a different primary fan code. The speed is unknown after a restart until it is set or read exactly.

## 0.8.1

- Fixed five-speed readback when the local adapter omits `Set_FanExtend`. With **Cloud sensors** enabled, Home Assistant uses a recent cloud reading when its primary fan code matches the local code.
- Leave ambiguous fan speeds unknown when a matching cloud reading is unavailable. Commands still go directly to the unit over the LAN.
- Verified on a V1.2.4 adapter that cloud status distinguishes speeds 1 and 2 and speeds 4 and 5. Added automated coverage for ambiguous readback and local control during a cloud outage.

## Earlier releases

See the [upstream release history](https://github.com/smurmann/godaikin/releases).
