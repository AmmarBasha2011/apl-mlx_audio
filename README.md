Last updated: 2026-12-05

# مكتبة mlx_audio للغة APL

مكتبة mlx_audio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mlx_audio`.

## التثبيت

```
عمار مكتبة تحميل mlx_audio
```

أو من داخل مشروعك:

```apl
استورد mlx_audio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mlx_audio`، فلازم تكون متسطبة:

```
pip install mlx-audio
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 22، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ملكس_اوديو_أساس_أساس_موديل_ارجس` | `mlx_audio.base.BaseModelArgs` | دالة |
| `ملكس_اوديو_أساس_أساس_موديل_ارجس_فروم_قاموس` | `mlx_audio.base.BaseModelArgs.from_dict` | دالة |
| `ملكس_اوديو_أساس_تشيك_اري_شاب` | `mlx_audio.base.check_array_shape` | دالة |
| `ملكس_اوديو_اوديو_يو_اقرأ` | `mlx_audio.audio_io.read` | دالة |
| `ملكس_اوديو_اوديو_يو_اكتب` | `mlx_audio.audio_io.write` | دالة |
| `ملكس_اوديو_اوديو_يو_سف_اقرأ` | `mlx_audio.audio_io.sf_read` | دالة |
| `ملكس_اوديو_اوديو_يو_سف_اكتب` | `mlx_audio.audio_io.sf_write` | دالة |
| `ملكس_اوديو_ريجيستري_كلاسيفي_موديل` | `mlx_audio.registry.classify_model` | دالة |
| `ملكس_اوديو_ريجيستري_موديل_نوع_فروم_إعداد` | `mlx_audio.registry.model_type_from_config` | دالة |
| `ملكس_اوديو_ريجيستري_هل_سوبورتيد_موديل` | `mlx_audio.registry.is_supported_model` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_بارس_تورن_ديتيكتيون` | `mlx_audio.realtime_vad.parse_turn_detection` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_تورن_ديتيكتور` | `mlx_audio.realtime_vad.TurnDetector` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_تورن_ديتيكتور_بوش` | `mlx_audio.realtime_vad.TurnDetector.push` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_تورن_ديتيكتور_ريسيت_تورن` | `mlx_audio.realtime_vad.TurnDetector.reset_turn` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_تورن_ديتيكتيون_خطأ` | `mlx_audio.realtime_vad.TurnDetectionError` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_تورن_يفينت` | `mlx_audio.realtime_vad.TurnEvent` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_تورن_يفينت_كيند` | `mlx_audio.realtime_vad.TurnEventKind` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_ستريمينج_فاد` | `mlx_audio.realtime_vad.StreamingVad` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_ستريمينج_فاد_بروسيس` | `mlx_audio.realtime_vad.StreamingVad.process` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_ستريمينج_فاد_ريسيت_تورن` | `mlx_audio.realtime_vad.StreamingVad.reset_turn` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_سيرفير_فاد_إعداد` | `mlx_audio.realtime_vad.ServerVadConfig` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_سيرفير_فاد_إعداد_إلى_قاموس` | `mlx_audio.realtime_vad.ServerVadConfig.to_dict` | دالة |
| `ملكس_اوديو_ريلتيم_فاد_VAD_FRAME_MS` | `mlx_audio.realtime_vad.VAD_FRAME_MS` | ثابت |
| `ملكس_اوديو_ريلتيم_فاد_VAD_FRAME_SIZE` | `mlx_audio.realtime_vad.VAD_FRAME_SIZE` | ثابت |
| `ملكس_اوديو_ريلتيم_فاد_VAD_عينة_RATE` | `mlx_audio.realtime_vad.VAD_SAMPLE_RATE` | ثابت |
| `ملكس_اوديو_ريلتيم_فاد_تورن_يفينت_كيند_سبيتش_ستارتيد` | `mlx_audio.realtime_vad.TurnEventKind.SPEECH_STARTED` | ثابت |
| `ملكس_اوديو_ريلتيم_فاد_تورن_يفينت_كيند_سبيتش_ستوبيد` | `mlx_audio.realtime_vad.TurnEventKind.SPEECH_STOPPED` | ثابت |
