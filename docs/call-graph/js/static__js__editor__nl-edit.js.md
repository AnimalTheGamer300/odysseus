# `static/js/editor/nl-edit.js` — definitions & call sites

23 definitions (regex-based, best-effort).
**Exports:** `CHECK_INSTRUCTION`, `OP_CATALOG`, `SYSTEM_INSTRUCTION`, `activeGuidance`, `buildPlannerMessage`, `colorForName`, `createNaturalLanguageEditor`, `default`, `ensureFormatCrop`, `ensureGenericAutoTone`, `extractJson`, `fetchStyleGuide`, `formatCropRect`, `getStyleGuide`, `isGenericIntent`, `localPlan`, `sanitizeSteps`, `setStyleGuide`

## `setStyleGuide` — function, line 151
- **called from:**
- `static/js/editor/nl-edit.js:151`
- `static/js/editor/nl-edit.js:168`

## `getStyleGuide` — function, line 155
- **called from:**
- `static/js/editor/nl-edit.js:155`

## `activeGuidance` — function, line 156
- **called from:**
- `static/js/editor/nl-edit.js:156`
- `static/js/editor/nl-edit.js:476`
- `static/js/editor/nl-edit.js:476`
- `static/js/editor/nl-edit.js:501`

## `fetchStyleGuide` — function, line 161
- **called from:**
- `static/js/editor/nl-edit.js:161`
- `static/js/editor/nl-edit.js:460`

## `_matchGuideIntent` — function, line 171
- **called from:**
- `static/js/editor/nl-edit.js:171`
- `static/js/editor/nl-edit.js:220`

## `buildPlannerMessage` — function, line 185
- **called from:**
- `static/js/editor/nl-edit.js:185`
- `static/js/editor/nl-edit.js:501`

## `isGenericIntent` — function, line 200
- **called from:**
- `static/js/editor/editor-agent.js:161`
- `static/js/editor/nl-edit.js:200`
- `static/js/editor/nl-edit.js:438`

## `colorForName` — function, line 213
- **called from:**
- `static/js/editor/nl-edit.js:213`
- `static/js/editor/nl-edit.js:321`
- `static/js/editor/nl-edit.js:334`

## `localPlan` — function, line 219
- **called from:**
- `static/js/editor/nl-edit.js:219`
- `static/js/editor/nl-edit.js:528`
- `static/js/galleryEditor.js:2692`

## `first` — arrow, line 224
- **called from:**
- `app.py:606`
- `app.py:612`
- `app.py:621`
- `core/database.py:3093`
- `core/database.py:3130`
- `core/database.py:3161`
- `core/session_manager.py:375`
- `core/session_manager.py:469`
- `core/session_manager.py:503`
- `core/session_manager.py:532`
- `core/session_manager.py:537`
- `core/session_manager.py:602`
- `core/session_manager.py:644`
- `core/session_manager.py:679`
- `core/session_manager.py:848`
- `core/session_manager.py:889`
- `core/session_manager.py:916`
- `core/session_manager.py:1010`
- `core/session_manager.py:1046`
- `core/session_manager.py:1066`
- `core/session_manager.py:1083`
- `mcp_servers/email_server.py:2837`
- `routes/api_token_routes.py:166`
- `routes/api_token_routes.py:200`
- `routes/assistant_routes.py:103`
- `routes/assistant_routes.py:116`
- `routes/assistant_routes.py:168`
- `routes/assistant_routes.py:215`
- `routes/assistant_routes.py:263`
- `routes/assistant_routes.py:282`
- `routes/assistant_routes.py:288`
- `routes/assistant_routes.py:308`
- `routes/assistant_routes.py:313`
- `routes/calendar_routes.py:96`
- `routes/calendar_routes.py:110`
- `routes/calendar_routes.py:196`
- `routes/calendar_routes.py:292`
- `routes/calendar_routes.py:300`
- `routes/calendar_routes.py:312`
- `routes/calendar_routes.py:344`
- `routes/calendar_routes.py:1350`
- `routes/calendar_routes.py:1600`
- `routes/calendar_routes.py:1644`
- `routes/chat_helpers.py:1060`
- `routes/chat_helpers.py:1638`
- `routes/chat_routes.py:1357`
- `routes/chat_routes.py:1950`
- `routes/chat_routes.py:1955`
- `routes/chat_routes.py:2169`
- `routes/chat_routes.py:2228`
- `routes/chat_routes.py:2273`
- `routes/chat_routes.py:3375`
- `routes/chat_routes.py:3416`
- `routes/chat_routes.py:3424`
- `routes/chat_routes.py:3439`
- `routes/chat_routes.py:5844`
- `routes/chatgpt_subscription_routes.py:101`
- `routes/chatgpt_subscription_routes.py:169`
- `routes/chatgpt_subscription_routes.py:175`
- `routes/chatgpt_subscription_routes.py:254`
- … +391 more (grep the name in repo)

## `sanitizeSteps` — function, line 383
- **called from:**
- `static/js/editor/nl-edit.js:383`
- `static/js/editor/nl-edit.js:529`
- `static/js/editor/nl-edit.js:588`

## `formatCropRect` — function, line 409
- **called from:**
- `static/js/editor/editor-agent.js:258`
- `static/js/editor/nl-edit.js:409`
- `static/js/editor/nl-edit.js:431`

## `ensureFormatCrop` — function, line 428
- **called from:**
- `static/js/editor/nl-edit.js:428`
- `static/js/editor/nl-edit.js:529`
- `static/js/editor/nl-edit.js:588`

## `ensureGenericAutoTone` — function, line 436
- **called from:**
- `static/js/editor/nl-edit.js:436`
- `static/js/editor/nl-edit.js:529`

## `extractJson` — function, line 443
- **called from:**
- `static/js/editor/nl-edit.js:443`
- `static/js/editor/nl-edit.js:504`

## `createNaturalLanguageEditor` — function, line 452
- **called from:**
- `static/js/editor/nl-edit.js:452`

## `ensureGuide` — function, line 457
- **called from:**
- `static/js/editor/nl-edit.js:457`
- `static/js/editor/nl-edit.js:520`

## `postJson` — function, line 463
- **called from:**
- `static/js/editor/nl-edit.js:463`
- `static/js/editor/nl-edit.js:477`
- `static/js/editor/nl-edit.js:502`

## `requestPlanEndpoint` — function, line 473
- **called from:**
- `static/js/editor/nl-edit.js:473`
- `static/js/editor/nl-edit.js:514`

## `requestViaChat` — function, line 490
- **called from:**
- `static/js/editor/nl-edit.js:490`
- `static/js/editor/nl-edit.js:514`

## `requestPlan` — function, line 512
- **called from:**
- `static/js/editor/nl-edit.js:512`
- `static/js/editor/nl-edit.js:526`
- `static/js/editor/nl-edit.js:586`

## `execute` — function, line 517
- **called from:**
- `core/database.py:146`
- `core/database.py:151`
- `core/database.py:158`
- `core/database.py:160`
- `core/database.py:547`
- `core/database.py:962`
- `core/database.py:965`
- `core/database.py:968`
- `core/database.py:980`
- `core/database.py:1003`
- `core/database.py:1005`
- `core/database.py:1025`
- `core/database.py:1027`
- `core/database.py:1047`
- `core/database.py:1049`
- `core/database.py:1068`
- `core/database.py:1076`
- `core/database.py:1092`
- `core/database.py:1099`
- `core/database.py:1100`
- `core/database.py:1121`
- `core/database.py:1124`
- `core/database.py:1145`
- `core/database.py:1148`
- `core/database.py:1149`
- `core/database.py:1169`
- `core/database.py:1172`
- `core/database.py:1192`
- `core/database.py:1195`
- `core/database.py:1222`
- `core/database.py:1225`
- `core/database.py:1226`
- `core/database.py:1247`
- `core/database.py:1250`
- `core/database.py:1251`
- `core/database.py:1272`
- `core/database.py:1275`
- `core/database.py:1295`
- `core/database.py:1298`
- `core/database.py:1300`
- `core/database.py:1302`
- `core/database.py:1304`
- `core/database.py:1323`
- `core/database.py:1326`
- `core/database.py:1346`
- `core/database.py:1349`
- `core/database.py:1370`
- `core/database.py:1373`
- `core/database.py:1394`
- `core/database.py:1397`
- `core/database.py:1416`
- `core/database.py:1419`
- `core/database.py:1442`
- `core/database.py:1459`
- `core/database.py:1462`
- `core/database.py:1464`
- `core/database.py:1466`
- `core/database.py:1468`
- `core/database.py:1470`
- `core/database.py:1472`
- … +728 more (grep the name in repo)

## `runSteps` — arrow, line 540
- **called from:**
- `static/js/editor/nl-edit.js:570`
- `static/js/editor/nl-edit.js:599`
