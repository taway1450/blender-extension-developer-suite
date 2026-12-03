# Feature-test progress, fake-bpy-module stubs, Blender main

Markers that pass, per feature, and the diagnostics on lines without a marker. Written by `--update` of
`check:features` and `check:ide` from the recorded results next to this file; do not edit. Guards are markers
that hold without ty-blender (`# bare-ok`) and are not counted in the assert_type and expected-error columns.

| Feature | assert_type | expected errors | guards | IDE | other diagnostics |
| --- | --- | --- | --- | --- | --- |
| addon_discovery | 19/19 | 12/12 | 4/4 | - | 0 |
| addon_preferences | 24/24 | 7/7 | 11/11 | 3/3 | 0 |
| api_types | 30/30 | 6/6 | 261/279 | 3/3 | 17 |
| assumptions | 27/27 | 82/82 | 17/17 | - | 0 |
| bpy_symbols | 153/153 | 46/46 | 9/9 | 2/2 | 0 |
| context_members | 56/56 | - | 16/16 | - | 0 |
| cross_addon | 21/21 | 8/8 | 3/3 | 24/24 | 0 |
| implied_narrowings | 8/8 | 72/72 | 25/25 | 3/3 | 0 |
| imprecise_annotations | 3/3 | 20/20 | 5/5 | 2/2 | 0 |
| inheritance | 81/81 | 41/41 | 19/19 | 5/5 | 0 |
| navigation | - | - | - | 47/47 | 0 |
| operator_calls | 31/31 | 34/34 | 5/5 | 5/5 | 0 |
| operator_properties | 54/54 | 12/12 | 11/11 | 5/5 | 0 |
| pointer_aliases | 9/9 | 6/6 | 5/5 | 1/1 | 0 |
| properties | 463/463 | 122/122 | 28/28 | 18/18 | 0 |
| property_wrappers | 20/20 | - | 3/3 | 6/6 | 0 |
| registration | 50/50 | 11/11 | 11/11 | 3/3 | 0 |
| registration_checks | 13/13 | 49/49 | 11/11 | - | 0 |
| type_narrowing | 66/71 | 2/2 | 26/26 | - | 3 |
| **total** | 1128/1133 | 530/530 | 470/488 | 127/127 | 20 |
