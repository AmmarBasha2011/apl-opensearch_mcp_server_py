Last updated: 2026-12-11

# مكتبة opensearch_mcp_server_py للغة APL

مكتبة mcp_server_opensearch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mcp_server_opensearch`.

## التثبيت

```
عمار مكتبة تحميل opensearch_mcp_server_py
```

أو من داخل مشروعك:

```apl
استورد mcp_server_opensearch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mcp_server_opensearch`، فلازم تكون متسطبة:

```
pip install opensearch-mcp-server-py
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 35، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكب_سيرفير_وبينسيرتش_بارس_ونكنون_ارجس_إلى_قاموس` | `mcp_server_opensearch.parse_unknown_args_to_dict` | دالة |
| `مكب_سيرفير_وبينسيرتش_تسجيل_إعداد_بدء_ميموري_مونيتور` | `mcp_server_opensearch.logging_config.start_memory_monitor` | دالة |
| `مكب_سيرفير_وبينسيرتش_تسجيل_إعداد_جسون_فورماتير` | `mcp_server_opensearch.logging_config.JsonFormatter` | دالة |
| `مكب_سيرفير_وبينسيرتش_تسجيل_إعداد_جسون_فورماتير_فورمات` | `mcp_server_opensearch.logging_config.JsonFormatter.format` | دالة |
| `مكب_سيرفير_وبينسيرتش_تسجيل_إعداد_كونفيجور_تسجيل` | `mcp_server_opensearch.logging_config.configure_logging` | دالة |
| `مكب_سيرفير_وبينسيرتش_تسجيل_إعداد_ميموري_مونيتور` | `mcp_server_opensearch.logging_config.memory_monitor` | دالة |
| `مكب_سيرفير_وبينسيرتش_تول_يكسيكوتور_يكسيكوت_تول` | `mcp_server_opensearch.tool_executor.execute_tool` | دالة |
| `مكب_سيرفير_وبينسيرتش_جلوبال_حالة_جلب_إعداد_ملف_مسار` | `mcp_server_opensearch.global_state.get_config_file_path` | دالة |
| `مكب_سيرفير_وبينسيرتش_جلوبال_حالة_جلب_بروفيل` | `mcp_server_opensearch.global_state.get_profile` | دالة |
| `مكب_سيرفير_وبينسيرتش_جلوبال_حالة_جلب_نمط` | `mcp_server_opensearch.global_state.get_mode` | دالة |
| `مكب_سيرفير_وبينسيرتش_جلوبال_حالة_ضبط_إعداد_ملف_مسار` | `mcp_server_opensearch.global_state.set_config_file_path` | دالة |
| `مكب_سيرفير_وبينسيرتش_جلوبال_حالة_ضبط_بروفيل` | `mcp_server_opensearch.global_state.set_profile` | دالة |
| `مكب_سيرفير_وبينسيرتش_جلوبال_حالة_ضبط_نمط` | `mcp_server_opensearch.global_state.set_mode` | دالة |
| `مكب_سيرفير_وبينسيرتش_ستديو_سيرفير_سيرف` | `mcp_server_opensearch.stdio_server.serve` | دالة |
| `مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_MCP_ستارليت_اب` | `mcp_server_opensearch.streaming_server.MCPStarletteApp` | دالة |
| `مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_MCP_ستارليت_اب_إنشاء_اب` | `mcp_server_opensearch.streaming_server.MCPStarletteApp.create_app` | دالة |
| `مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_MCP_ستارليت_اب_ليفيسبان` | `mcp_server_opensearch.streaming_server.MCPStarletteApp.lifespan` | دالة |
| `مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_MCP_ستارليت_اب_هاندل_س` | `mcp_server_opensearch.streaming_server.MCPStarletteApp.handle_sse` | دالة |
| `مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_MCP_ستارليت_اب_هاندل_ستريمابل_هتب` | `mcp_server_opensearch.streaming_server.MCPStarletteApp.handle_streamable_http` | دالة |
| `مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_MCP_ستارليت_اب_هاندل_هيلث` | `mcp_server_opensearch.streaming_server.MCPStarletteApp.handle_health` | دالة |
| `مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_إنشاء_مكب_سيرفير` | `mcp_server_opensearch.streaming_server.create_mcp_server` | دالة |
| `مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_سيرف` | `mcp_server_opensearch.streaming_server.serve` | دالة |
| `مكب_سيرفير_وبينسيرتش_سيرفير_ينستروكتيونس_ار_سكيلس_ينابليد` | `mcp_server_opensearch.server_instructions.are_skills_enabled` | دالة |
| `مكب_سيرفير_وبينسيرتش_سيرفير_ينستروكتيونس_جلب_سيرفير_ينستروكتيونس` | `mcp_server_opensearch.server_instructions.get_server_instructions` | دالة |
| `مكب_سيرفير_وبينسيرتش_سيرفير_ينستروكتيونس_هل_ديناميك_نمط_ينابليد` | `mcp_server_opensearch.server_instructions.is_dynamic_mode_enabled` | دالة |
| `مكب_سيرفير_وبينسيرتش_سيرفير_ينستروكتيونس_هل_هيدير_اوث_ينابليد` | `mcp_server_opensearch.server_instructions.is_header_auth_enabled` | دالة |
| `مكب_سيرفير_وبينسيرتش_سيرفير_ينستروكتيونس_يملك_بريكونفيجوريد_كونيكتيون` | `mcp_server_opensearch.server_instructions.has_preconfigured_connection` | دالة |
| `مكب_سيرفير_وبينسيرتش_كلوستيرس_ينفورماتيون_أضف_كلوستير` | `mcp_server_opensearch.clusters_information.add_cluster` | دالة |
| `مكب_سيرفير_وبينسيرتش_كلوستيرس_ينفورماتيون_جلب_كلوستير` | `mcp_server_opensearch.clusters_information.get_cluster` | دالة |
| `مكب_سيرفير_وبينسيرتش_كلوستيرس_ينفورماتيون_حمّل_كلوستيرس_فروم_يامل` | `mcp_server_opensearch.clusters_information.load_clusters_from_yaml` | دالة |
| `مكب_سيرفير_وبينسيرتش_كلوستيرس_ينفورماتيون_كلوستير_معلومات` | `mcp_server_opensearch.clusters_information.ClusterInfo` | دالة |
| `مكب_سيرفير_وبينسيرتش_كلينت_كونتيكست_كلينت_اسم_ميدليوار` | `mcp_server_opensearch.client_context.ClientNameMiddleware` | دالة |
| `مكب_سيرفير_وبينسيرتش_مين` | `mcp_server_opensearch.main` | دالة |
| `مكب_سيرفير_وبينسيرتش_ينستال_هوكس_ينستال_هوكس` | `mcp_server_opensearch.install_hooks.install_hooks` | دالة |
| `مكب_سيرفير_وبينسيرتش_ينستالير_شغّل_ينستال` | `mcp_server_opensearch.installer.run_install` | دالة |
| `مكب_سيرفير_وبينسيرتش_ينستال_هوكس_SAVE_برومبت` | `mcp_server_opensearch.install_hooks.SAVE_PROMPT` | ثابت |
| `مكب_سيرفير_وبينسيرتش_ينستال_هوكس_سيرتش_برومبت` | `mcp_server_opensearch.install_hooks.SEARCH_PROMPT` | ثابت |
| `مكب_سيرفير_وبينسيرتش_ينستال_هوكس_كلاود_CODE_STOP_كوماند` | `mcp_server_opensearch.install_hooks.CLAUDE_CODE_STOP_COMMAND` | ثابت |
| `مكب_سيرفير_وبينسيرتش_ينستال_هوكس_كلاود_CODE_سيرتش_كوماند` | `mcp_server_opensearch.install_hooks.CLAUDE_CODE_SEARCH_COMMAND` | ثابت |
| `مكب_سيرفير_وبينسيرتش_ينستال_هوكس_كورسور_STOP_كوماند` | `mcp_server_opensearch.install_hooks.CURSOR_STOP_COMMAND` | ثابت |
| `مكب_سيرفير_وبينسيرتش_ينستال_هوكس_كورسور_سيسيون_START_كوماند` | `mcp_server_opensearch.install_hooks.CURSOR_SESSION_START_COMMAND` | ثابت |
| `مكب_سيرفير_وبينسيرتش_ينستالير_KIRO_ستيرينج_كونتينت` | `mcp_server_opensearch.installer.KIRO_STEERING_CONTENT` | ثابت |
| `مكب_سيرفير_وبينسيرتش_ينستالير_SAVE_برومبت` | `mcp_server_opensearch.installer.SAVE_PROMPT` | ثابت |
| `مكب_سيرفير_وبينسيرتش_ينستالير_سيرتش_برومبت` | `mcp_server_opensearch.installer.SEARCH_PROMPT` | ثابت |
| `مكب_سيرفير_وبينسيرتش_ينستالير_كلاود_MD_كونتينت` | `mcp_server_opensearch.installer.CLAUDE_MD_CONTENT` | ثابت |
