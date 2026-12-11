"""مولّد تلقائياً — مكتبة opensearch_mcp_server_py لـ APL.

مكتبة mcp_server_opensearch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_server_opensearch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENSEARCH_MCP_SERVER_PY_FUNCS = {
    "مكب_سيرفير_وبينسيرتش_بارس_ونكنون_ارجس_إلى_قاموس": "mcp_server_opensearch.parse_unknown_args_to_dict",
    "مكب_سيرفير_وبينسيرتش_تسجيل_إعداد_بدء_ميموري_مونيتور": "mcp_server_opensearch.logging_config.start_memory_monitor",
    "مكب_سيرفير_وبينسيرتش_تسجيل_إعداد_جسون_فورماتير": "mcp_server_opensearch.logging_config.JsonFormatter",
    "مكب_سيرفير_وبينسيرتش_تسجيل_إعداد_جسون_فورماتير_فورمات": "mcp_server_opensearch.logging_config.JsonFormatter.format",
    "مكب_سيرفير_وبينسيرتش_تسجيل_إعداد_كونفيجور_تسجيل": "mcp_server_opensearch.logging_config.configure_logging",
    "مكب_سيرفير_وبينسيرتش_تسجيل_إعداد_ميموري_مونيتور": "mcp_server_opensearch.logging_config.memory_monitor",
    "مكب_سيرفير_وبينسيرتش_تول_يكسيكوتور_يكسيكوت_تول": "mcp_server_opensearch.tool_executor.execute_tool",
    "مكب_سيرفير_وبينسيرتش_جلوبال_حالة_جلب_إعداد_ملف_مسار": "mcp_server_opensearch.global_state.get_config_file_path",
    "مكب_سيرفير_وبينسيرتش_جلوبال_حالة_جلب_بروفيل": "mcp_server_opensearch.global_state.get_profile",
    "مكب_سيرفير_وبينسيرتش_جلوبال_حالة_جلب_نمط": "mcp_server_opensearch.global_state.get_mode",
    "مكب_سيرفير_وبينسيرتش_جلوبال_حالة_ضبط_إعداد_ملف_مسار": "mcp_server_opensearch.global_state.set_config_file_path",
    "مكب_سيرفير_وبينسيرتش_جلوبال_حالة_ضبط_بروفيل": "mcp_server_opensearch.global_state.set_profile",
    "مكب_سيرفير_وبينسيرتش_جلوبال_حالة_ضبط_نمط": "mcp_server_opensearch.global_state.set_mode",
    "مكب_سيرفير_وبينسيرتش_ستديو_سيرفير_سيرف": "mcp_server_opensearch.stdio_server.serve",
    "مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_MCP_ستارليت_اب": "mcp_server_opensearch.streaming_server.MCPStarletteApp",
    "مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_MCP_ستارليت_اب_إنشاء_اب": "mcp_server_opensearch.streaming_server.MCPStarletteApp.create_app",
    "مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_MCP_ستارليت_اب_ليفيسبان": "mcp_server_opensearch.streaming_server.MCPStarletteApp.lifespan",
    "مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_MCP_ستارليت_اب_هاندل_س": "mcp_server_opensearch.streaming_server.MCPStarletteApp.handle_sse",
    "مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_MCP_ستارليت_اب_هاندل_ستريمابل_هتب": "mcp_server_opensearch.streaming_server.MCPStarletteApp.handle_streamable_http",
    "مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_MCP_ستارليت_اب_هاندل_هيلث": "mcp_server_opensearch.streaming_server.MCPStarletteApp.handle_health",
    "مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_إنشاء_مكب_سيرفير": "mcp_server_opensearch.streaming_server.create_mcp_server",
    "مكب_سيرفير_وبينسيرتش_ستريمينج_سيرفير_سيرف": "mcp_server_opensearch.streaming_server.serve",
    "مكب_سيرفير_وبينسيرتش_سيرفير_ينستروكتيونس_ار_سكيلس_ينابليد": "mcp_server_opensearch.server_instructions.are_skills_enabled",
    "مكب_سيرفير_وبينسيرتش_سيرفير_ينستروكتيونس_جلب_سيرفير_ينستروكتيونس": "mcp_server_opensearch.server_instructions.get_server_instructions",
    "مكب_سيرفير_وبينسيرتش_سيرفير_ينستروكتيونس_هل_ديناميك_نمط_ينابليد": "mcp_server_opensearch.server_instructions.is_dynamic_mode_enabled",
    "مكب_سيرفير_وبينسيرتش_سيرفير_ينستروكتيونس_هل_هيدير_اوث_ينابليد": "mcp_server_opensearch.server_instructions.is_header_auth_enabled",
    "مكب_سيرفير_وبينسيرتش_سيرفير_ينستروكتيونس_يملك_بريكونفيجوريد_كونيكتيون": "mcp_server_opensearch.server_instructions.has_preconfigured_connection",
    "مكب_سيرفير_وبينسيرتش_كلوستيرس_ينفورماتيون_أضف_كلوستير": "mcp_server_opensearch.clusters_information.add_cluster",
    "مكب_سيرفير_وبينسيرتش_كلوستيرس_ينفورماتيون_جلب_كلوستير": "mcp_server_opensearch.clusters_information.get_cluster",
    "مكب_سيرفير_وبينسيرتش_كلوستيرس_ينفورماتيون_حمّل_كلوستيرس_فروم_يامل": "mcp_server_opensearch.clusters_information.load_clusters_from_yaml",
    "مكب_سيرفير_وبينسيرتش_كلوستيرس_ينفورماتيون_كلوستير_معلومات": "mcp_server_opensearch.clusters_information.ClusterInfo",
    "مكب_سيرفير_وبينسيرتش_كلينت_كونتيكست_كلينت_اسم_ميدليوار": "mcp_server_opensearch.client_context.ClientNameMiddleware",
    "مكب_سيرفير_وبينسيرتش_مين": "mcp_server_opensearch.main",
    "مكب_سيرفير_وبينسيرتش_ينستال_هوكس_ينستال_هوكس": "mcp_server_opensearch.install_hooks.install_hooks",
    "مكب_سيرفير_وبينسيرتش_ينستالير_شغّل_ينستال": "mcp_server_opensearch.installer.run_install",
}

OPENSEARCH_MCP_SERVER_PY_CONSTS = {
    "مكب_سيرفير_وبينسيرتش_ينستال_هوكس_SAVE_برومبت": "mcp_server_opensearch.install_hooks.SAVE_PROMPT",
    "مكب_سيرفير_وبينسيرتش_ينستال_هوكس_سيرتش_برومبت": "mcp_server_opensearch.install_hooks.SEARCH_PROMPT",
    "مكب_سيرفير_وبينسيرتش_ينستال_هوكس_كلاود_CODE_STOP_كوماند": "mcp_server_opensearch.install_hooks.CLAUDE_CODE_STOP_COMMAND",
    "مكب_سيرفير_وبينسيرتش_ينستال_هوكس_كلاود_CODE_سيرتش_كوماند": "mcp_server_opensearch.install_hooks.CLAUDE_CODE_SEARCH_COMMAND",
    "مكب_سيرفير_وبينسيرتش_ينستال_هوكس_كورسور_STOP_كوماند": "mcp_server_opensearch.install_hooks.CURSOR_STOP_COMMAND",
    "مكب_سيرفير_وبينسيرتش_ينستال_هوكس_كورسور_سيسيون_START_كوماند": "mcp_server_opensearch.install_hooks.CURSOR_SESSION_START_COMMAND",
    "مكب_سيرفير_وبينسيرتش_ينستالير_KIRO_ستيرينج_كونتينت": "mcp_server_opensearch.installer.KIRO_STEERING_CONTENT",
    "مكب_سيرفير_وبينسيرتش_ينستالير_SAVE_برومبت": "mcp_server_opensearch.installer.SAVE_PROMPT",
    "مكب_سيرفير_وبينسيرتش_ينستالير_سيرتش_برومبت": "mcp_server_opensearch.installer.SEARCH_PROMPT",
    "مكب_سيرفير_وبينسيرتش_ينستالير_كلاود_MD_كونتينت": "mcp_server_opensearch.installer.CLAUDE_MD_CONTENT",
}

IMPORT_MODULES = ['mcp_server_opensearch', 'mcp_server_opensearch.client_context', 'mcp_server_opensearch.clusters_information', 'mcp_server_opensearch.global_state', 'mcp_server_opensearch.install_hooks', 'mcp_server_opensearch.installer', 'mcp_server_opensearch.logging_config', 'mcp_server_opensearch.server_instructions', 'mcp_server_opensearch.stdio_server', 'mcp_server_opensearch.streaming_server', 'mcp_server_opensearch.tool_executor']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_server_opensearch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENSEARCH_MCP_SERVER_PY_HELP = [
    "# opensearch_mcp_server_py - مكتبة mcp_server_opensearch للغة APL",
]

_OPENSEARCH_MCP_SERVER_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opensearch_mcp_server_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENSEARCH_MCP_SERVER_PY_CONSTS:
        return OPENSEARCH_MCP_SERVER_PY_CONSTS[word]
    if word in OPENSEARCH_MCP_SERVER_PY_FUNCS:
        return OPENSEARCH_MCP_SERVER_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENSEARCH_MCP_SERVER_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENSEARCH_MCP_SERVER_PY_TOKEN.sub(_opensearch_mcp_server_py_replace, text)
