# `static/js/chatRenderer.js` — definitions & call sites

108 definitions (regex-based, best-effort).
**Exports:** `addMessage`, `appendReportButton`, `applyModelColor`, `buildAttachCards`, `buildFetchedImagePreview`, `buildFindingsBox`, `buildImageBubble`, `buildRagSourcesBox`, `buildSourcesBox`, `copyMessageText`, `createMsgFooter`, `createUserMsgFooter`, `default`, `displayMetrics`, `getImageCost`, `getModelCost`, `getModelInfo`, `getSessionCost`, `getToolActionTarget`, `getToolIcon`, `hideWelcomeScreen`, `isCostTrackedEndpoint`, `isLocalEndpoint`, `isSubscriptionEndpoint`, `modelColor`, `modelRouteLabel`, `recordSessionMetricsCost`, `removeAskUserCards`, `renderAskUserCard`, `renderToolIcon`, `replyModelPair`, `resetSessionCost`, `roleTimestamp`, `safeDisplayImageSrc`, `safeToolScreenshotSrc`, `sameModelName`, `setUserModePill`, `shortModel`, `showWelcomeScreen`, `stripToolBlocks`, `updateMessageAttachments`, `updateSessionCostUI`

## `getToolIcon` — function, line 68
- **called from:**
- `static/js/chatRenderer.js:68`
- `static/js/chatRenderer.js:347`

## `_safeHref` — function, line 85
- **called from:**
- `static/js/chatRenderer.js:85`
- `static/js/chatRenderer.js:351`
- `static/js/chatRenderer.js:1620`
- `static/js/chatRenderer.js:1676`

## `safeToolScreenshotSrc` — function, line 94
- **called from:**
- `static/js/chat.js:436`
- `static/js/chat.js:515`
- `static/js/chat.js:5739`
- `static/js/chatRenderer.js:94`
- `static/js/chatRenderer.js:3442`

## `safeDisplayImageSrc` — function, line 102
- **called from:**
- `static/js/chatRenderer.js:102`
- `static/js/chatRenderer.js:119`
- `static/js/chatRenderer.js:2041`
- `static/js/compare/stream.js:610`
- `static/js/group.js:924`

## `buildFetchedImagePreview` — function, line 117
- **called from:**
- `static/js/chat.js:5729`
- `static/js/chat.js:7445`
- `static/js/chatRenderer.js:117`
- `static/js/chatRenderer.js:3482`
- `static/js/compare/stream.js:654`

## `_isPrivateBrowserTool` — function, line 135
- **called from:**
- `static/js/chat.js:381`
- `static/js/chat.js:502`
- `static/js/chat.js:5557`
- `static/js/chat.js:5558`
- `static/js/chat.js:5563`
- `static/js/chat.js:5703`
- `static/js/chat.js:5740`
- `static/js/chatRenderer.js:135`
- `static/js/chatRenderer.js:3443`
- `static/js/chatRenderer.js:3473`

## `_privateBrowserActionLabel` — function, line 144
- **called from:**
- `static/js/chat.js:390`
- `static/js/chat.js:442`
- `static/js/chat.js:487`
- `static/js/chat.js:505`
- `static/js/chatRenderer.js:144`
- `static/js/chatRenderer.js:362`

## `_privateBrowserUrlFromCommand` — function, line 158
- **called from:**
- `static/js/chat.js:404`
- `static/js/chat.js:437`
- `static/js/chat.js:488`
- `static/js/chat.js:506`
- `static/js/chatRenderer.js:158`
- `static/js/chatRenderer.js:357`
- `static/js/chatRenderer.js:3444`

## `_safeExternalToolUrl` — function, line 173
- **called from:**
- `static/js/chat.js:3862`
- `static/js/chat.js:3877`
- `static/js/chat.js:3879`
- `static/js/chat.js:3909`
- `static/js/chatRenderer.js:173`
- `static/js/chatRenderer.js:188`
- `static/js/chatRenderer.js:190`
- `static/js/chatRenderer.js:220`
- `static/js/chatRenderer.js:290`

## `_webFetchUrlFromCommand` — function, line 183
- **called from:**
- `static/js/chat.js:3872`
- `static/js/chat.js:3955`
- `static/js/chatRenderer.js:183`
- `static/js/chatRenderer.js:290`
- `static/js/chatRenderer.js:388`

## `_webSearchQueryFromCommand` — function, line 194
- **called from:**
- `static/js/chat.js:3883`
- `static/js/chat.js:3946`
- `static/js/chatRenderer.js:194`
- `static/js/chatRenderer.js:379`

## `_searxngSearchUrl` — function, line 205
- **called from:**
- `static/js/chat.js:3894`
- `static/js/chatRenderer.js:205`

## `_toolHeaderLinkHtml` — function, line 219
- **called from:**
- `static/js/chat.js:3908`
- `static/js/chat.js:3958`
- `static/js/chatRenderer.js:219`
- `static/js/chatRenderer.js:391`

## `_toolHeaderHashLinkHtml` — function, line 225
- **called from:**
- `static/js/chat.js:3914`
- `static/js/chat.js:3994`
- `static/js/chatRenderer.js:225`
- `static/js/chatRenderer.js:428`

## `_calendarEventUidFromToolData` — function, line 232
- **called from:**
- `static/js/chat.js:3921`
- `static/js/chat.js:3969`
- `static/js/chatRenderer.js:232`
- `static/js/chatRenderer.js:294`
- `static/js/chatRenderer.js:402`

## `_safeToolTargetId` — function, line 242
- **called from:**
- `static/js/chatRenderer.js:242`
- `static/js/chatRenderer.js:249`
- `static/js/chatRenderer.js:261`

## `_hashTargetFromText` — function, line 247
- **called from:**
- `static/js/chatRenderer.js:247`
- `static/js/chatRenderer.js:317`
- `static/js/chatRenderer.js:335`
- `static/js/chatRenderer.js:341`

## `_toolOutputText` — function, line 252
- **called from:**
- `static/js/chatRenderer.js:252`
- `static/js/chatRenderer.js:281`

## `_target` — function, line 260
- **called from:**
- `static/js/chatRenderer.js:260`
- `static/js/chatRenderer.js:273`
- `static/js/chatRenderer.js:295`
- `static/js/chatRenderer.js:314`
- `static/js/chatRenderer.js:318`
- `static/js/chatRenderer.js:321`
- `static/js/chatRenderer.js:325`
- `static/js/chatRenderer.js:329`
- `static/js/chatRenderer.js:335`
- `static/js/chatRenderer.js:338`
- `static/js/chatRenderer.js:341`

## `_emailTarget` — function, line 265
- **called from:**
- `static/js/chatRenderer.js:265`
- `static/js/chatRenderer.js:335`
- `static/js/chatRenderer.js:424`

## `clean` — arrow, line 272
- **called from:**
- `routes/codex_routes.py:362`
- `routes/codex_routes.py:363`
- `routes/codex_routes.py:364`
- `routes/codex_routes.py:365`
- `routes/codex_routes.py:366`
- `routes/codex_routes.py:367`
- `scripts/build_odysseus_v55_web_synthesis_teacher_sft.py:294`
- `scripts/build_odysseus_v55_web_synthesis_teacher_sft.py:335`
- `scripts/build_odysseus_v55_web_synthesis_teacher_sft.py:336`
- `scripts/build_odysseus_v56_broad_web_teacher_sft.py:300`
- `scripts/build_odysseus_v56_broad_web_teacher_sft.py:343`
- `scripts/build_odysseus_v56_broad_web_teacher_sft.py:344`
- `src/visual_report.py:98`
- `static/js/chat.js:3937`
- `static/js/chat.js:3937`
- `static/js/chatRenderer.js:273`
- `static/js/chatRenderer.js:273`
- `static/js/editor/nl-edit.js:203`

## `getToolActionTarget` — function, line 277
- **called from:**
- `static/js/chatRenderer.js:277`
- `static/js/chatRenderer.js:349`

## `renderToolIcon` — function, line 346
- **called from:**
- `static/js/chat.js:5554`
- `static/js/chat.js:5705`
- `static/js/chat.js:7415`
- `static/js/chat.js:7434`
- `static/js/chatRenderer.js:346`
- `static/js/chatRenderer.js:3479`

## `_browserPreviewHtml` — function, line 356
- **called from:**
- `static/js/chatRenderer.js:356`
- `static/js/chatRenderer.js:3446`

## `_renderAssistantBody` — function, line 365
- **called from:**
- `static/js/chatRenderer.js:365`
- `static/js/chatRenderer.js:3691`

## `_toolDisplayInfo` — function, line 373
- **called from:**
- `static/js/chat.js:3940`
- `static/js/chat.js:5552`
- `static/js/chat.js:5702`
- `static/js/chatRenderer.js:373`
- `static/js/chatRenderer.js:3477`

## `_suppressRawToolOutput` — function, line 454
- **called from:**
- `static/js/chat.js:4020`
- `static/js/chat.js:5673`
- `static/js/chatRenderer.js:454`
- `static/js/chatRenderer.js:3439`

## `_makeActionBtn` — function, line 471
- **called from:**
- `static/js/chatRenderer.js:471`
- `static/js/chatRenderer.js:2395`
- `static/js/chatRenderer.js:2573`

## `_attachIcon` — function, line 483
- **called from:**
- `static/js/chatRenderer.js:483`
- `static/js/chatRenderer.js:622`

## `_formatSize` — function, line 494
- **called from:**
- `static/js/chatRenderer.js:494`
- `static/js/chatRenderer.js:631`

## `buildAttachCards` — function, line 503
- **called from:**
- `static/js/chatRenderer.js:503`
- `static/js/chatRenderer.js:648`
- `static/js/chatRenderer.js:3743`

## `_reveal` — arrow, line 556
- **called from:**
- `static/js/chatRenderer.js:568`

## `updateMessageAttachments` — function, line 644
- **called from:**
- `static/js/chat.js:3151`
- `static/js/chatRenderer.js:644`

## `_openImageLightbox` — function, line 655
- **called from:**
- `static/js/chatRenderer.js:521`
- `static/js/chatRenderer.js:655`

## `_onKey` — arrow, line 677
- **called from:**
_no local callers found (framework-called, dynamic, or dead — check before deleting)_

## `_close` — arrow, line 678
- **called from:**
- `static/js/chat.js:7870`
- `static/js/chat.js:7878`
- `static/js/chat.js:7886`
- `static/js/chat.js:7889`
- `static/js/chatRenderer.js:677`
- `static/js/document.js:8109`
- `static/js/document.js:8140`
- `static/js/document.js:8147`
- `static/js/document.js:8153`
- `static/js/modelPicker.js:210`
- `static/js/modelPicker.js:233`
- `static/js/modelPicker.js:698`
- `static/js/modelPicker.js:826`
- `static/js/modelPicker.js:864`
- `static/js/settings.js:3493`
- `static/js/settings.js:3502`

## `_closeVisionEditor` — function, line 708
- **called from:**
- `static/js/chatRenderer.js:708`
- `static/js/chatRenderer.js:714`
- `static/js/chatRenderer.js:717`
- `static/js/chatRenderer.js:763`
- `static/js/chatRenderer.js:783`
- `static/js/chatRenderer.js:805`

## `_openVisionEditor` — function, line 712
- **called from:**
- `static/js/chatRenderer.js:588`
- `static/js/chatRenderer.js:712`

## `_saveVisionText` — arrow, line 743
- **called from:**
- `static/js/chatRenderer.js:761`
- `static/js/chatRenderer.js:782`

## `escapeRegex` — function, line 847
- **called from:**
- `static/js/chatRenderer.js:847`

## `stripExecutedFence` — function, line 851
- **called from:**
- `static/js/chatRenderer.js:851`

## `loadExecFenceRegex` — function, line 864
- **called from:**
- `static/js/chatRenderer.js:864`
- `static/js/chatRenderer.js:890`

## `shortModel` — function, line 1008
- **called from:**
- `static/js/chatRenderer.js:1008`
- `static/js/chatRenderer.js:1037`
- `static/js/chatRenderer.js:1037`
- `static/js/chatRenderer.js:1064`
- `static/js/chatRenderer.js:1070`
- `static/js/chatRenderer.js:1070`
- `static/js/chatRenderer.js:1159`
- `static/js/group.js:736`

## `modelValue` — function, line 1027
- **called from:**
- `static/js/chatRenderer.js:1027`
- `static/js/chatRenderer.js:1033`
- `static/js/chatRenderer.js:1034`
- `static/js/chatRenderer.js:1041`
- `static/js/chatRenderer.js:1054`
- `static/js/chatRenderer.js:1055`
- `static/js/chatRenderer.js:1056`
- `static/js/chatRenderer.js:1057`
- `static/js/chatRenderer.js:1075`
- `static/js/chatRenderer.js:1076`
- `static/js/chatRenderer.js:1078`
- `static/js/chatRenderer.js:1089`

## `sameModelName` — function, line 1032
- **called from:**
- `static/js/chatRenderer.js:1032`
- `static/js/chatRenderer.js:1063`
- `static/js/chatRenderer.js:3378`
- `static/js/chatRenderer.js:3605`

## `shortEndpointLabel` — function, line 1040
- **called from:**
- `static/js/chatRenderer.js:1040`
- `static/js/chatRenderer.js:1066`
- `static/js/chatRenderer.js:1067`

## `modelRouteLabel` — function, line 1046
- **called from:**
- `static/js/chatRenderer.js:1046`
- `static/js/chatRenderer.js:3366`
- `static/js/chatRenderer.js:3578`

## `replyModelPair` — function, line 1073
- **called from:**
- `static/js/chatRenderer.js:1073`
- `static/js/chatRenderer.js:3358`
- `static/js/chatRenderer.js:3576`

## `modelColor` — function, line 1105
- **called from:**
- `static/js/chatRenderer.js:1105`
- `static/js/chatRenderer.js:1133`
- `static/js/cookbookServe.js:1182`
- `static/js/models.js:104`

## `getModelInfo` — function, line 1117
- **called from:**
- `static/js/chatRenderer.js:1117`
- `static/js/chatRenderer.js:1158`

## `_fmtCtx` — function, line 1123
- **called from:**
- `static/js/chatRenderer.js:1123`
- `static/js/chatRenderer.js:1176`
- `static/js/chatRenderer.js:1177`
- `static/js/chatRenderer.js:1180`
- `static/js/chatRenderer.js:1192`
- `static/js/chatRenderer.js:1194`

## `applyModelColor` — function, line 1131
- **called from:**
- `static/js/chatRenderer.js:1131`
- `static/js/chatRenderer.js:3385`
- `static/js/chatRenderer.js:3609`
- `static/js/group.js:739`

## `getModelCost` — function, line 1228
- **called from:**
- `static/js/chatRenderer.js:1228`
- `static/js/chatRenderer.js:1300`
- `static/js/compare/stream.js:826`
- `static/js/compare/vote.js:111`

## `isLocalEndpoint` — function, line 1245
- **called from:**
- `static/js/chatRenderer.js:1245`
- `static/js/chatRenderer.js:1285`

## `isSubscriptionEndpoint` — function, line 1267
- **called from:**
- `static/js/chatRenderer.js:1267`
- `static/js/chatRenderer.js:1285`

## `_currentEndpointUrl` — function, line 1279
- **called from:**
- `static/js/chatRenderer.js:1279`
- `static/js/chatRenderer.js:1295`

## `isCostTrackedEndpoint` — function, line 1284
- **called from:**
- `static/js/chatRenderer.js:1210`
- `static/js/chatRenderer.js:1284`
- `static/js/chatRenderer.js:1297`
- `static/js/slashCommands.js:2038`

## `_billableCost` — function, line 1289
- **called from:**
- `static/js/chatRenderer.js:1289`
- `static/js/chatRenderer.js:1307`
- `static/js/chatRenderer.js:1319`

## `_metricsBillableCost` — function, line 1304
- **called from:**
- `static/js/chatRenderer.js:1304`
- `static/js/chatRenderer.js:1438`
- `static/js/chatRenderer.js:2656`

## `getImageCost` — function, line 1333
- **called from:**
- `static/js/chatRenderer.js:1333`
- `static/js/chatRenderer.js:2238`

## `_readCostLedger` — function, line 1359
- **called from:**
- `static/js/chatRenderer.js:1359`
- `static/js/chatRenderer.js:1370`
- `static/js/chatRenderer.js:1395`
- `static/js/chatRenderer.js:1410`
- `static/js/chatRenderer.js:1473`
- `static/js/chatRenderer.js:1489`

## `_writeCostLedger` — function, line 1365
- **called from:**
- `static/js/chatRenderer.js:1365`
- `static/js/chatRenderer.js:1387`
- `static/js/chatRenderer.js:1412`
- `static/js/chatRenderer.js:1482`
- `static/js/chatRenderer.js:1491`

## `_readCostRunLedger` — function, line 1369
- **called from:**
- `static/js/chatRenderer.js:1369`
- `static/js/chatRenderer.js:1396`
- `static/js/chatRenderer.js:1413`
- `static/js/chatRenderer.js:1464`

## `_writeCostRunLedger` — function, line 1382
- **called from:**
- `static/js/chatRenderer.js:1382`
- `static/js/chatRenderer.js:1415`
- `static/js/chatRenderer.js:1485`

## `getSessionCost` — function, line 1391
- **called from:**
- `static/js/chatRenderer.js:1391`
- `static/js/chatRenderer.js:1426`
- `static/js/chatRenderer.js:2714`
- `static/js/slashCommands.js:2039`

## `resetSessionCost` — function, line 1406
- **called from:**
- `static/js/chatRenderer.js:1406`

## `updateSessionCostUI` — function, line 1421
- **called from:**
- `static/js/chatRenderer.js:1417`
- `static/js/chatRenderer.js:1421`
- `static/js/chatRenderer.js:1497`
- `static/js/sessions.js:2400`

## `recordSessionMetricsCost` — function, line 1436
- **called from:**
- `static/js/chat.js:5416`
- `static/js/chat.js:5439`
- `static/js/chat.js:7519`
- `static/js/chatRenderer.js:1436`
- `static/js/chatRenderer.js:2668`

## `writeCost` — arrow, line 1461
- **called from:**
- `static/js/chatRenderer.js:1503`

## `guardedWrite` — arrow, line 1501
- **called from:**
- `static/js/chatRenderer.js:1514`
- `static/js/chatRenderer.js:1518`
- `static/js/chatRenderer.js:1521`

## `roleTimestamp` — function, line 1529
- **called from:**
- `static/js/chat.js:8841`
- `static/js/chatRenderer.js:1529`
- `static/js/chatRenderer.js:3386`
- `static/js/chatRenderer.js:3610`
- `static/js/chatRenderer.js:3892`

## `userModePill` — function, line 1543
- **called from:**
- `static/js/chatRenderer.js:1543`
- `static/js/chatRenderer.js:1566`
- `static/js/chatRenderer.js:3596`

## `setUserModePill` — function, line 1561
- **called from:**
- `static/js/chat.js:4727`
- `static/js/chatRenderer.js:1561`

## `stripToolBlocks` — function, line 1576
- **called from:**
- `static/js/chat.js:1441`
- `static/js/chatRenderer.js:1576`
- `static/js/chatRenderer.js:1602`
- `static/js/chatRenderer.js:3616`

## `copyMessageText` — function, line 1600
- **called from:**
- `static/js/chatRenderer.js:1600`
- `static/js/chatRenderer.js:2343`
- `static/js/slashCommands.js:407`

## `buildSourcesBox` — function, line 1609
- **called from:**
- `static/js/chat.js:7663`
- `static/js/chatRenderer.js:1609`
- `static/js/chatRenderer.js:3398`
- `static/js/chatRenderer.js:3400`
- `static/js/chatRenderer.js:3654`
- `static/js/chatRenderer.js:3656`

## `buildRagSourcesBox` — function, line 1645
- **called from:**
- `static/js/chat.js:7667`
- `static/js/chatRenderer.js:1645`
- `static/js/chatRenderer.js:3407`
- `static/js/chatRenderer.js:3663`

## `buildFindingsBox` — function, line 1664
- **called from:**
- `static/js/chat.js:3706`
- `static/js/chat.js:6223`
- `static/js/chat.js:6236`
- `static/js/chat.js:7664`
- `static/js/chat.js:8827`
- `static/js/chat.js:8998`
- `static/js/chatRenderer.js:1664`
- `static/js/chatRenderer.js:3403`
- `static/js/chatRenderer.js:3659`

## `appendReportButton` — function, line 1700
- **called from:**
- `static/js/chat.js:1408`
- `static/js/chatRenderer.js:1700`

## `_appendContinuePrompt` — function, line 1705
- **called from:**
- `static/js/chatRenderer.js:1702`
- `static/js/chatRenderer.js:1705`

## `_appendReportButton` — function, line 1715
- **called from:**
- `static/js/chatRenderer.js:1701`
- `static/js/chatRenderer.js:1715`
- `static/js/chatRenderer.js:3705`

## `resolveDocumentPlaceholderLinks` — function, line 1798
- **called from:**
- `static/js/chatRenderer.js:1798`
- `static/js/chatRenderer.js:3337`
- `static/js/chatRenderer.js:3618`

## `_activateEntityAnchor` — function, line 1817
- **called from:**
- `static/js/chatRenderer.js:1817`
- `static/js/chatRenderer.js:2002`
- `static/js/chatRenderer.js:2019`

## `fallback` — arrow, line 1884
- **called from:**
- `static/js/chat.js:6362`
- `static/js/chatRenderer.js:1899`
- `static/js/chatRenderer.js:1901`
- `static/js/cookbook.js:1281`
- `static/js/document.js:17487`
- `static/js/galleryEditor.js:4553`
- `static/js/galleryEditor.js:4559`
- `static/js/galleryEditor.js:4572`
- `static/js/galleryEditor.js:4575`
- `static/js/langIcons.js:149`
- `static/js/slashCommands.js:3265`
- `static/js/tasks.js:470`
- `static/js/tasks.js:472`

## `_isEntityHref` — arrow, line 1988
- **called from:**
- `static/js/chatRenderer.js:1992`

## `buildImageBubble` — function, line 2025
- **called from:**
- `static/js/chatRenderer.js:2025`
- `static/js/chatRenderer.js:3497`

## `hideWelcomeScreen` — function, line 2247
- **called from:**
- `static/app.js:1996`
- `static/app.js:2618`
- `static/app.js:3992`
- `static/app.js:3999`
- `static/js/chat.js:8830`
- `static/js/chatRenderer.js:2247`
- `static/js/chatRenderer.js:3233`
- `static/js/sessions.js:214`
- `static/js/sessions.js:3454`

## `showWelcomeScreen` — function, line 2258
- **called from:**
- `static/app.js:891`
- `static/js/chatRenderer.js:2258`
- `static/js/keyboard-shortcuts.js:217`
- `static/js/sessions.js:536`
- `static/js/sessions.js:2240`
- `static/js/sessions.js:2492`
- `static/js/sessions.js:2506`
- `static/js/sessions.js:2715`

## `_hasAdjacentUserPrompt` — function, line 2308
- **called from:**
- `static/js/chatRenderer.js:2308`
- `static/js/chatRenderer.js:2355`

## `createMsgFooter` — function, line 2330
- **called from:**
- `static/js/chat.js:2639`
- `static/js/chat.js:6317`
- `static/js/chat.js:6393`
- `static/js/chat.js:6637`
- `static/js/chat.js:6732`
- `static/js/chat.js:7129`
- `static/js/chat.js:7659`
- `static/js/chat.js:8850`
- `static/js/chatRenderer.js:2330`
- `static/js/chatRenderer.js:2926`
- `static/js/chatRenderer.js:3507`
- `static/js/chatRenderer.js:3888`
- `static/js/group.js:956`

## `handler` — method?, line 2356
- **called from:**
- `tests/process_resource_helpers.py:74`
- `tests/process_resource_helpers.py:83`
- `tests/test_admin_tools_registry.py:44`
- `tests/test_api_token_routes.py:125`
- `tests/test_contacts_add_null_name.py:44`
- `tests/test_contacts_add_null_name.py:52`
- `tests/test_contacts_add_null_name.py:59`
- `tests/test_contacts_import_nonstring.py:22`
- `tests/test_delete_user_invalidates_token_cache.py:56`
- `tests/test_delete_user_invalidates_token_cache.py:66`
- `tests/test_delete_user_invalidates_token_cache.py:76`
- `tests/test_embeddings_client.py:15`
- `tests/test_hwfit_gpu_count_nonnumeric.py:75`
- `tests/test_hwfit_gpu_count_nonnumeric.py:86`
- `tests/test_hwfit_gpu_count_nonnumeric.py:101`
- `static/app.js:402`
- `static/app.js:3980`
- `static/js/chat.js:5560`
- `static/js/chatRenderer.js:2340`
- `static/js/chatRenderer.js:2347`
- `static/js/chatRenderer.js:2356`
- `static/js/chatRenderer.js:2360`
- `static/js/chatRenderer.js:2367`
- `static/js/chatRenderer.js:2371`
- `static/js/chatRenderer.js:2375`
- `static/js/chatRenderer.js:2379`
- `static/js/chatRenderer.js:2396`
- `static/js/chatRenderer.js:2433`
- `static/js/chatRenderer.js:2546`
- `static/js/chatRenderer.js:2550`
- `static/js/chatRenderer.js:2554`
- `static/js/chatRenderer.js:2561`
- `static/js/chatRenderer.js:2574`
- `static/js/chatRenderer.js:2611`
- `static/js/compare/scoreboard.js:42`
- `static/js/cookbook-hwfit.js:2750`
- `static/js/editor/wire-extra-menus.js:131`
- `static/js/emailLibrary/index.js:2947`
- `static/js/emailLibrary/reader.js:134`
- `static/js/galleryEditor.js:11724`
- `static/js/init.js:122`
- `static/js/markdown.js:416`
- `static/js/slashCommands.js:2507`
- `static/js/slashCommands.js:6345`
- `static/js/slashCommands.js:6354`
- `static/js/slashCommands.js:6390`
- `static/js/slashCommands.js:6399`
- `static/js/slashCommands.js:6414`
- `static/js/windowDrag.js:311`

## `closeMenu` — arrow, line 2423
- **called from:**
- `static/js/calendar.js:643`
- `static/js/calendar.js:648`
- `static/js/chatRenderer.js:2432`
- `static/js/chatRenderer.js:2610`
- `static/js/compare/panes.js:674`
- `static/js/compare/panes.js:923`
- `static/js/cookbookServe.js:2647`
- `static/js/cookbookServe.js:2776`
- `static/js/cookbookServe.js:2814`
- `static/js/cookbookServe.js:2836`
- `static/js/cookbookServe.js:2866`
- `static/js/document.js:11730`
- `static/js/document.js:11734`
- `static/js/document.js:11745`
- `static/js/document.js:11767`
- `static/js/editor/wire-selection-controls.js:302`
- `static/js/editor/wire-selection-controls.js:305`

## `closeDetail` — arrow, line 2479
- **called from:**
- `static/js/chatRenderer.js:2495`

## `createUserMsgFooter` — function, line 2538
- **called from:**
- `static/js/chatRenderer.js:2538`
- `static/js/chatRenderer.js:3894`

## `closeMenu` — arrow, line 2601
- **called from:**
- `static/js/calendar.js:643`
- `static/js/calendar.js:648`
- `static/js/chatRenderer.js:2432`
- `static/js/chatRenderer.js:2610`
- `static/js/compare/panes.js:674`
- `static/js/compare/panes.js:923`
- `static/js/cookbookServe.js:2647`
- `static/js/cookbookServe.js:2776`
- `static/js/cookbookServe.js:2814`
- `static/js/cookbookServe.js:2836`
- `static/js/cookbookServe.js:2866`
- `static/js/document.js:11730`
- `static/js/document.js:11734`
- `static/js/document.js:11745`
- `static/js/document.js:11767`
- `static/js/editor/wire-selection-controls.js:302`
- `static/js/editor/wire-selection-controls.js:305`

## `displayMetrics` — function, line 2640
- **called from:**
- `static/js/chat.js:5424`
- `static/js/chat.js:5445`
- `static/js/chat.js:6368`
- `static/js/chat.js:7574`
- `static/js/chat.js:7670`
- `static/js/chatRenderer.js:2640`
- `static/js/chatRenderer.js:3508`
- `static/js/chatRenderer.js:3889`

## `fmtNum` — arrow, line 2815
- **called from:**
- `static/js/chatRenderer.js:2825`
- `static/js/chatRenderer.js:2826`
- `static/js/chatRenderer.js:2831`

## `removeAskUserCards` — function, line 2961
- **called from:**
- `static/js/chatRenderer.js:2961`
- `static/js/chatRenderer.js:3059`

## `_markAskUserAnswered` — function, line 2976
- **called from:**
- `static/js/chatRenderer.js:2976`
- `static/js/chatRenderer.js:3001`
- `static/js/chatRenderer.js:3108`
- `static/js/chatRenderer.js:3111`
- `static/js/chatRenderer.js:3159`
- `static/js/chatRenderer.js:3161`

## `_answerAskUserCards` — function, line 2998
- **called from:**
- `static/js/chatRenderer.js:2998`
- `static/js/chatRenderer.js:3241`

## `_handleAskUserShortcut` — function, line 3011
- **called from:**
- `static/js/chatRenderer.js:3011`

## `renderAskUserCard` — function, line 3048
- **called from:**
- `static/js/chat.js:5872`
- `static/js/chatRenderer.js:3048`
- `static/js/chatRenderer.js:3519`
- `static/js/compare/stream.js:221`

## `emojiText` — arrow, line 3068
- **called from:**
- `static/js/chatRenderer.js:3073`
- `static/js/chatRenderer.js:3132`
- `static/js/chatRenderer.js:3137`

## `send` — arrow, line 3098
- **called from:**
- `src/process_lifecycle.py:478`
- `src/process_lifecycle.py:516`
- `tests/test_history_display_model_hydration.py:539`
- `tests/test_history_display_model_hydration.py:546`
- `tests/test_security_regressions.py:1397`
- `static/app.js:160`
- `static/app.js:161`
- `static/app.js:163`
- `static/app.js:166`
- `static/app.js:168`
- `static/app.js:4199`
- `static/js/chat.js:2616`
- `static/js/chat.js:8655`
- `static/js/chatRenderer.js:3165`
- `static/js/chatRenderer.js:3190`
- `static/js/chatRenderer.js:3192`
- `static/js/document.js:3663`

## `submit` — arrow, line 3185
- **called from:**
- `mcp_servers/email_server.py:1997`
- `routes/model_routes.py:1637`
- `scripts/audit_sft_corpus_with_deepseek.py:310`
- `scripts/cook_sft_alex_conversations.py:270`
- `scripts/generate_sft_environment_expansion.py:348`
- `scripts/generate_sft_flow_variants_with_kimi.py:166`
- `scripts/judge_seeded_harness_replay.py:164`
- `scripts/odysseus_conversation_qa.py:1273`
- `scripts/repair_sft_corpus_with_kimi.py:214`
- `services/search/core.py:1169`
- `src/model_discovery.py:233`
- `src/service_health.py:183`
- `tests/test_auth_config_lock_concurrency.py:75`
- `tests/test_auth_config_lock_concurrency.py:94`
- `tests/test_auth_config_lock_concurrency.py:119`
- `tests/test_auth_config_lock_concurrency.py:145`
- `tests/test_auth_config_lock_concurrency.py:240`
- `tests/test_auth_config_lock_concurrency.py:241`
- `tests/test_replace_messages_upload_reservations.py:243`
- `tests/test_replace_messages_upload_reservations.py:245`
- `tests/test_spec_router_request_scope.py:42`
- `tests/test_spec_router_request_scope.py:43`
- `tests/test_upload_handler_atomicity.py:206`
- `tests/test_upload_handler_atomicity.py:209`
- `tests/test_upload_handler_cleanup.py:312`
- `tests/test_upload_handler_cleanup.py:318`
- `tests/test_upload_handler_cleanup.py:346`
- `tests/test_upload_handler_cleanup.py:348`
- `tests/test_worker_runtime.py:108`
- `static/js/chat.js:9027`
- `static/js/chatRenderer.js:3199`
- `static/js/document.js:9393`
- `static/js/document.js:9416`
- `static/js/document.js:9452`
- `static/js/document.js:9459`
- `static/js/document.js:9490`
- `static/js/document.js:9497`

## `addMessage` — function, line 3231
- **called from:**
- `static/app.js:3832`
- `static/app.js:3993`
- `static/js/backgroundToolJobs.js:119`
- `static/js/chat.js:1826`
- `static/js/chat.js:2828`
- `static/js/chat.js:2839`
- `static/js/chat.js:3064`
- `static/js/chatRenderer.js:3231`
- `static/js/sessions.js:296`
- `static/js/sessions.js:2493`

## `_renderVariant` — arrow, line 3794
- **called from:**
- `static/js/chatRenderer.js:3801`
- `static/js/chatRenderer.js:3855`

## `switchFn` — arrow, line 3851
- **called from:**
- `static/js/chatRenderer.js:3867`
- `static/js/chatRenderer.js:3868`
- `static/js/chatRenderer.js:3869`
- `static/js/chatRenderer.js:3870`
