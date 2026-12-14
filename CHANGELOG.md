## [4.1.2](https://github.com/cmroche/moonraker-api/compare/v4.1.1...v4.1.2) (2026-12-14)


### Bug Fixes

* handle simultaneous WebSocket loop completion ([#58](https://github.com/cmroche/moonraker-api/issues/58)) ([d9d6eae](https://github.com/cmroche/moonraker-api/commit/d9d6eae2cf08d29d26b0b5ea4f0ce500c5c64aef))

## [4.1.1](https://github.com/cmroche/moonraker-api/compare/v4.1.0...v4.1.1) (2026-12-13)


### Bug Fixes

* drop unused async-timeout dependency ([#51](https://github.com/cmroche/moonraker-api/issues/51)) ([b893cdc](https://github.com/cmroche/moonraker-api/commit/b893cdcc5b210a73e004f4d65c92b6ef34732162)), closes [#48](https://github.com/cmroche/moonraker-api/issues/48)

# [4.1.0](https://github.com/cmroche/moonraker-api/compare/v4.0.1...v4.1.0) (2026-11-21)


### Features

* discover registered temperature sensors ([#44](https://github.com/cmroche/moonraker-api/issues/44)) ([6b387c7](https://github.com/cmroche/moonraker-api/commit/6b387c7496e3433833b47547aca79ae5e9584973))

## [4.0.1](https://github.com/cmroche/moonraker-api/compare/v4.0.0...v4.0.1) (2026-11-21)


### Bug Fixes

* preserve websocket request and session lifecycles ([#43](https://github.com/cmroche/moonraker-api/issues/43)) ([449f05e](https://github.com/cmroche/moonraker-api/commit/449f05e5c3c2d6dfedea03d88d5d32cfcfd60df8))

# [4.0.0](https://github.com/cmroche/moonraker-api/compare/v3.0.1...v4.0.0) (2026-06-10)


* feat!: Add support for route_prefix ([fd4c30d](https://github.com/cmroche/moonraker-api/commit/fd4c30df169ba4d0b268ef3ac6d8654fad7c49fd))


### BREAKING CHANGES

* `route_prefix` changes the positional constructor signature.
Use keyword arguments or update positional calls accordingly.

Co-authored-by: wilmarguida <w.denouden@guida.nl>
Signed-off-by: wilmarguida <w.denouden@guida.nl>

## [3.0.1](https://github.com/cmroche/moonraker-api/compare/v3.0.0...v3.0.1) (2026-06-10)


### Bug Fixes

* constrain PyPI build metadata ([f774a27](https://github.com/cmroche/moonraker-api/commit/f774a27ff02e30ba5318158dcb26b614fb90ae66))

# [3.0.0](https://github.com/cmroche/moonraker-api/compare/v2.0.6...v3.0.0) (2026-06-10)


* feat!: drop support for end-of-life Python versions ([ca54718](https://github.com/cmroche/moonraker-api/commit/ca54718e42e0e543441d720418d16d31b7e4af36))


### BREAKING CHANGES

* Package metadata now requires Python 3.10 or newer.

## [2.0.6](https://github.com/cmroche/moonraker-api/compare/v2.0.5...v2.0.6) (2024-08-11)


### Bug Fixes

* Forcing release ([#8](https://github.com/cmroche/moonraker-api/issues/8)) ([ac0ffad](https://github.com/cmroche/moonraker-api/commit/ac0ffadb1da20cda741995e36468bf32ea2278b5))

## [2.0.5](https://github.com/cmroche/moonraker-api/compare/v2.0.4...v2.0.5) (2022-02-13)


### Bug Fixes

* Push new package with version ([21745a5](https://github.com/cmroche/moonraker-api/commit/21745a54384f9f22bc73abc7fe6b56c0c9198a3e))

## [2.0.4](https://github.com/cmroche/moonraker-api/compare/v2.0.3...v2.0.4) (2021-12-05)


### Bug Fixes

* Use aiohttp provided receive timeout. ([e5fffd1](https://github.com/cmroche/moonraker-api/commit/e5fffd1562eea26c02f6c496d3decc3490290bb7))

## [2.0.3](https://github.com/cmroche/moonraker-api/compare/v2.0.2...v2.0.3) (2021-12-05)


### Bug Fixes

* Add websocket receive timeout ([9cbe0ed](https://github.com/cmroche/moonraker-api/commit/9cbe0edbbcd5d77d55631c0915aa6ef8e232b580))

## [2.0.2](https://github.com/cmroche/moonraker-api/compare/v2.0.1...v2.0.2) (2021-12-01)


### Bug Fixes

* Catch request exceptions correctly ([e464d90](https://github.com/cmroche/moonraker-api/commit/e464d902a23b4ddf0fc6862d1dec5d98517e090f))

## [2.0.1](https://github.com/cmroche/moonraker-api/compare/v2.0.0...v2.0.1) (2021-11-26)


### Bug Fixes

* Check event even when not blocking ([f7a1cb5](https://github.com/cmroche/moonraker-api/commit/f7a1cb51d5c87aaed0171503e9da811a8b1783ad))
* No longer allow non-blocking ([3f66cb9](https://github.com/cmroche/moonraker-api/commit/3f66cb9dc8424d75ce457924b6400fccbd25cfae))
* Pass exceptions to connect ([14bc667](https://github.com/cmroche/moonraker-api/commit/14bc6675c8c87be492dd8caa394a1c4736a14dea))

# [2.0.0](https://github.com/cmroche/moonraker-api/compare/v1.0.0...v2.0.0) (2021-11-21)


### Bug Fixes

* Improve ready state detection ([918d9e1](https://github.com/cmroche/moonraker-api/commit/918d9e189c22c912283fffad8db81c0af5d81e49))
* Use random transaction ID ([23dec7f](https://github.com/cmroche/moonraker-api/commit/23dec7fbf5ea1a52221947847ac7b80a0f29fd58))


### Features

* Remove WEBSOCKET_STATE_READY ([f9d2875](https://github.com/cmroche/moonraker-api/commit/f9d287599d016ee78faad60634c4ba8239b8a951))


### BREAKING CHANGES

* Readyness is no longer considered a websocket state and should be determined by checking the klipper status

# 1.0.0 (2021-11-21)


### Bug Fixes

* Able to send and receive responses ([7fcd63f](https://github.com/cmroche/moonraker-api/commit/7fcd63fcb6516215db40da5b5053f4e281ba79aa))
* Control loop checks stop state ([15b004b](https://github.com/cmroche/moonraker-api/commit/15b004b408bae05fb1f4c6c1c3d7afa0925cfaef))
* Drop exception from notification handler ([f99a953](https://github.com/cmroche/moonraker-api/commit/f99a95308eefb6185d87092de901e106de75fe5e))
* Missing annotations import ([ef2503a](https://github.com/cmroche/moonraker-api/commit/ef2503ab00f83b53fb76cddb496b8f1c0f592ac2))
* Propagate ClientNotAuthorizedError to connect ([ca28a59](https://github.com/cmroche/moonraker-api/commit/ca28a59938daea219c87cb641dcb4a27cdd1ab52))
* Python 3.9 compat ([e83f9e9](https://github.com/cmroche/moonraker-api/commit/e83f9e9b67ea0a3819dbfe18e0cd177a0ca1fa09))
* Return value for MoonrakerClient.connect() ([8bf544b](https://github.com/cmroche/moonraker-api/commit/8bf544b66dd8ddf72155f5c9e6df246d6375eec9))
* Use of TypedDict ([6359a1a](https://github.com/cmroche/moonraker-api/commit/6359a1a70052fe7f49fedeaa83e9ec954e420600))
* Wrap RPC notifications into task ([848c139](https://github.com/cmroche/moonraker-api/commit/848c1394209a37b82fe7965e5b632697d9678fcc))


### Features

* Add authentication via API key ([0bb416a](https://github.com/cmroche/moonraker-api/commit/0bb416a8638bd22e96ae74190dc05e455683a047))
* Add notification handler ([d8d09b1](https://github.com/cmroche/moonraker-api/commit/d8d09b1522b926c24a4f71a98ba9357b8713b142))
* Add printer administration functions ([908682f](https://github.com/cmroche/moonraker-api/commit/908682f5236cfdddf636a7f485e483c77a354e2a))
* Add support for errors in rpc response ([132f6a2](https://github.com/cmroche/moonraker-api/commit/132f6a2e35f1d12b0894c28fb222652d8fe24554))
* Allow passing external aiohttp session ([a522e8b](https://github.com/cmroche/moonraker-api/commit/a522e8b090556ff0ea8869772e9df02c221bfbe4))
* Better result messages ([a561dd2](https://github.com/cmroche/moonraker-api/commit/a561dd29b284b3f8c77fc1612e7450d856985ae8))
* Client API connection handling ([0be83ba](https://github.com/cmroche/moonraker-api/commit/0be83ba4086177b737d2c40b1885518a384e7256))
* Improved run loop and exception handling ([516d03e](https://github.com/cmroche/moonraker-api/commit/516d03e97204160c4519e1b0a83c3df485156082))
* Remove module APIs, add call_method() ([2ee436c](https://github.com/cmroche/moonraker-api/commit/2ee436c14ebf22a777967001e0f5fdd3a2e0ec8a))
