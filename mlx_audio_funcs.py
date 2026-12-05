"""مولّد تلقائياً — مكتبة mlx_audio لـ APL.

مكتبة mlx_audio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mlx_audio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MLX_AUDIO_FUNCS = {
    "ملكس_اوديو_أساس_أساس_موديل_ارجس": "mlx_audio.base.BaseModelArgs",
    "ملكس_اوديو_أساس_أساس_موديل_ارجس_فروم_قاموس": "mlx_audio.base.BaseModelArgs.from_dict",
    "ملكس_اوديو_أساس_تشيك_اري_شاب": "mlx_audio.base.check_array_shape",
    "ملكس_اوديو_اوديو_يو_اقرأ": "mlx_audio.audio_io.read",
    "ملكس_اوديو_اوديو_يو_اكتب": "mlx_audio.audio_io.write",
    "ملكس_اوديو_اوديو_يو_سف_اقرأ": "mlx_audio.audio_io.sf_read",
    "ملكس_اوديو_اوديو_يو_سف_اكتب": "mlx_audio.audio_io.sf_write",
    "ملكس_اوديو_ريجيستري_كلاسيفي_موديل": "mlx_audio.registry.classify_model",
    "ملكس_اوديو_ريجيستري_موديل_نوع_فروم_إعداد": "mlx_audio.registry.model_type_from_config",
    "ملكس_اوديو_ريجيستري_هل_سوبورتيد_موديل": "mlx_audio.registry.is_supported_model",
    "ملكس_اوديو_ريلتيم_فاد_بارس_تورن_ديتيكتيون": "mlx_audio.realtime_vad.parse_turn_detection",
    "ملكس_اوديو_ريلتيم_فاد_تورن_ديتيكتور": "mlx_audio.realtime_vad.TurnDetector",
    "ملكس_اوديو_ريلتيم_فاد_تورن_ديتيكتور_بوش": "mlx_audio.realtime_vad.TurnDetector.push",
    "ملكس_اوديو_ريلتيم_فاد_تورن_ديتيكتور_ريسيت_تورن": "mlx_audio.realtime_vad.TurnDetector.reset_turn",
    "ملكس_اوديو_ريلتيم_فاد_تورن_ديتيكتيون_خطأ": "mlx_audio.realtime_vad.TurnDetectionError",
    "ملكس_اوديو_ريلتيم_فاد_تورن_يفينت": "mlx_audio.realtime_vad.TurnEvent",
    "ملكس_اوديو_ريلتيم_فاد_تورن_يفينت_كيند": "mlx_audio.realtime_vad.TurnEventKind",
    "ملكس_اوديو_ريلتيم_فاد_ستريمينج_فاد": "mlx_audio.realtime_vad.StreamingVad",
    "ملكس_اوديو_ريلتيم_فاد_ستريمينج_فاد_بروسيس": "mlx_audio.realtime_vad.StreamingVad.process",
    "ملكس_اوديو_ريلتيم_فاد_ستريمينج_فاد_ريسيت_تورن": "mlx_audio.realtime_vad.StreamingVad.reset_turn",
    "ملكس_اوديو_ريلتيم_فاد_سيرفير_فاد_إعداد": "mlx_audio.realtime_vad.ServerVadConfig",
    "ملكس_اوديو_ريلتيم_فاد_سيرفير_فاد_إعداد_إلى_قاموس": "mlx_audio.realtime_vad.ServerVadConfig.to_dict",
}

MLX_AUDIO_CONSTS = {
    "ملكس_اوديو_ريلتيم_فاد_VAD_FRAME_MS": "mlx_audio.realtime_vad.VAD_FRAME_MS",
    "ملكس_اوديو_ريلتيم_فاد_VAD_FRAME_SIZE": "mlx_audio.realtime_vad.VAD_FRAME_SIZE",
    "ملكس_اوديو_ريلتيم_فاد_VAD_عينة_RATE": "mlx_audio.realtime_vad.VAD_SAMPLE_RATE",
    "ملكس_اوديو_ريلتيم_فاد_تورن_يفينت_كيند_سبيتش_ستارتيد": "mlx_audio.realtime_vad.TurnEventKind.SPEECH_STARTED",
    "ملكس_اوديو_ريلتيم_فاد_تورن_يفينت_كيند_سبيتش_ستوبيد": "mlx_audio.realtime_vad.TurnEventKind.SPEECH_STOPPED",
}

IMPORT_MODULES = ['mlx_audio', 'mlx_audio.audio_io', 'mlx_audio.base', 'mlx_audio.realtime_vad', 'mlx_audio.registry']
IMPORT_CHECK = r"(?<![\w.])(?:mlx_audio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MLX_AUDIO_HELP = [
    "# mlx_audio - مكتبة mlx_audio للغة APL",
]

_MLX_AUDIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mlx_audio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MLX_AUDIO_CONSTS:
        return MLX_AUDIO_CONSTS[word]
    if word in MLX_AUDIO_FUNCS:
        return MLX_AUDIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MLX_AUDIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MLX_AUDIO_TOKEN.sub(_mlx_audio_replace, text)
