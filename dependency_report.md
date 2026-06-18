# Streamware Dependency Analysis Report

Project root: `/home/tom/github/stream-ware/streamware`

Total modules: 141

Total lines of code: 58,717


## 📦 Module Summary

| Module | Lines | Classes | Functions |
|--------|-------|---------|-----------|
| `streamware.quick_cli` | 3515 | 1 | 63 |
| `streamware.realtime_visualizer` | 3336 | 12 | 61 |
| `streamware.components.live_narrator` | 1942 | 4 | 34 |
| `streamware.response_filter` | 1238 | 0 | 21 |
| `streamware.components.network_scan` | 1001 | 1 | 27 |
| `streamware.setup_utils` | 986 | 2 | 22 |
| `streamware.detection_pipeline` | 833 | 6 | 16 |
| `streamware.frame_diff_dsl` | 823 | 11 | 30 |
| `tests.test_extended` | 822 | 18 | 53 |
| `streamware.svg_visualizer` | 800 | 8 | 16 |
| `streamware.timing_logger` | 728 | 3 | 28 |
| `streamware.components.smart_monitor` | 716 | 4 | 22 |
| `streamware.components.media` | 711 | 1 | 24 |
| `streamware.motion_tracker` | 696 | 7 | 36 |
| `streamware.components.tracking` | 684 | 3 | 22 |
| `streamware.components.motion_diff` | 649 | 2 | 19 |
| `streamware.context_builder` | 633 | 5 | 17 |
| `streamware.smart_detector` | 633 | 4 | 11 |
| `streamware.components.stream` | 616 | 1 | 24 |
| `streamware.motion_dsl` | 616 | 4 | 22 |

## 🔗 Dependency Structure

```mermaid
graph TD
    subgraph examples
        examples___init__[__init__]
        examples_advanced_patterns[advanced_patterns]
        examples_automation_mouse_control[mouse_control]
        examples_basic_usage[basic_usage]
        examples_communication_slack_bot[slack_bot]
        examples_data-pipelines_api_to_database[api_to_database]
        examples_deploy_examples[deploy_examples]
        examples_dsl_examples[dsl_examples]
        examples_llm-ai_chat_assistant[chat_assistant]
        examples_llm-ai_multi_provider[multi_provider]
    end
    subgraph scripts
        scripts_analyze_dependencies[analyze_dependencies]
        scripts_atomize_module[atomize_module]
    end
    subgraph streamware
        streamware___init__[__init__]
        streamware_analysis_exporter[analysis_exporter]
        streamware_animal_detector[animal_detector]
        streamware_cli[cli]
        streamware_components___init__[__init__]
        streamware_components_automation[automation]
        streamware_components_curllm[curllm]
        streamware_components_deploy[deploy]
        streamware_components_desktop[desktop]
        streamware_components_discord[discord]
    end
    subgraph tests
        tests___init__[__init__]
        tests_conftest[conftest]
        tests_mock_ollama[mock_ollama]
        tests_test_communication[test_communication]
        tests_test_config_provider[test_config_provider]
        tests_test_extended[test_extended]
        tests_test_llm_components[test_llm_components]
        tests_test_llm_edge_cases[test_llm_edge_cases]
        tests_test_llm_integration[test_llm_integration]
        tests_test_quick_cli_config[test_quick_cli_config]
    end
    examples_advanced_patterns --> streamware_exceptions
    examples_advanced_patterns --> streamware_presets
    examples_advanced_patterns --> streamware_dsl
    examples_advanced_patterns --> streamware_components_setup
    examples_advanced_patterns --> streamware_components_kafka
    examples_advanced_patterns --> streamware___init__
    examples_advanced_patterns --> streamware_motion_dsl
    examples_advanced_patterns --> streamware_components_whatsapp
    examples_advanced_patterns --> streamware_uri
    examples_advanced_patterns --> streamware_analysis_exporter
    examples_advanced_patterns --> streamware_components_service
    examples_advanced_patterns --> streamware_svg_visualizer
    examples_advanced_patterns --> streamware_frame_diff_dsl
    examples_advanced_patterns --> streamware_image_optimize
    examples_advanced_patterns --> streamware_components_http
    examples_advanced_patterns --> streamware_components_voice
    examples_advanced_patterns --> streamware_components_vscode_bot
    examples_advanced_patterns --> streamware_motion_tracker
    examples_advanced_patterns --> streamware_performance_manager
    examples_advanced_patterns --> streamware_components_smart_monitor
    examples_advanced_patterns --> streamware_detection_pipeline
    examples_advanced_patterns --> streamware_components_stream
    examples_advanced_patterns --> streamware_quick_cli
    examples_advanced_patterns --> streamware_parallel_processor
    examples_advanced_patterns --> streamware_components_live_narrator
    examples_advanced_patterns --> streamware_components_slack
    examples_advanced_patterns --> streamware_image_optimizer
    examples_advanced_patterns --> streamware_components_ssh
    examples_advanced_patterns --> streamware_components_email
    examples_advanced_patterns --> streamware_components___init__
    examples_advanced_patterns --> streamware_ramdisk_capture
    examples_advanced_patterns --> streamware_components_automation
    examples_advanced_patterns --> streamware_components_registry
    examples_advanced_patterns --> streamware_components_telegram
    examples_advanced_patterns --> streamware_helpers
    examples_advanced_patterns --> streamware_timing_logger
    examples_advanced_patterns --> streamware_setup_utils
    examples_advanced_patterns --> streamware_components_tracking
    examples_advanced_patterns --> streamware_llm_client
    examples_advanced_patterns --> streamware_tts
    examples_advanced_patterns --> streamware_components_llm
    examples_advanced_patterns --> streamware_context_builder
    examples_advanced_patterns --> streamware_dsl_visualizer
    examples_advanced_patterns --> streamware_animal_detector
    examples_advanced_patterns --> streamware_components_voice_keyboard
    examples_advanced_patterns --> streamware_core
    examples_advanced_patterns --> streamware_components_template
    examples_advanced_patterns --> streamware_handler
    examples_advanced_patterns --> streamware_keyframe_extractor
    examples_advanced_patterns --> streamware_components_postgres
```


## 🔄 Circular Dependencies

✅ No circular dependencies found.


## 📋 Duplicate Code

Found **43** duplicate code blocks:

### Duplicate pair
- `/home/tom/github/stream-ware/streamware/test_communication.py:90-172`
- `/home/tom/github/stream-ware/streamware/tests/test_communication.py:82-164`

### Duplicate pair
- `/home/tom/github/stream-ware/streamware/test_communication.py:246-327`
- `/home/tom/github/stream-ware/streamware/tests/test_communication.py:225-306`

### Duplicate pair
- `/home/tom/github/stream-ware/streamware/test_communication.py:332-391`
- `/home/tom/github/stream-ware/streamware/tests/test_communication.py:311-370`

### Duplicate pair
- `/home/tom/github/stream-ware/streamware/test_communication.py:485-543`
- `/home/tom/github/stream-ware/streamware/tests/test_communication.py:450-508`

### Duplicate pair
- `/home/tom/github/stream-ware/streamware/test_communication.py:18-27`
- `/home/tom/github/stream-ware/streamware/tests/test_communication.py:18-27`

### Duplicate pair
- `/home/tom/github/stream-ware/streamware/test_communication.py:30-48`
- `/home/tom/github/stream-ware/streamware/tests/test_communication.py:30-48`

### Duplicate pair
- `/home/tom/github/stream-ware/streamware/test_communication.py:93-102`
- `/home/tom/github/stream-ware/streamware/tests/test_communication.py:85-94`

### Duplicate pair
- `/home/tom/github/stream-ware/streamware/test_communication.py:105-128`
- `/home/tom/github/stream-ware/streamware/tests/test_communication.py:97-120`

### Duplicate pair
- `/home/tom/github/stream-ware/streamware/test_communication.py:131-149`
- `/home/tom/github/stream-ware/streamware/tests/test_communication.py:123-141`

### Duplicate pair
- `/home/tom/github/stream-ware/streamware/test_communication.py:151-172`
- `/home/tom/github/stream-ware/streamware/tests/test_communication.py:143-164`


## 🔍 Similar Function Names

Functions with similar names that might be candidates for consolidation:

- **main**: `examples.advanced_patterns.main`, `examples.basic_usage.main`, `examples.deploy_examples.main`, `examples.dsl_examples.main`, `examples.llm-ai.chat_assistant.main`
- **process**: `examples.advanced_patterns.process`, `examples.advanced_patterns.process`, `examples.advanced_patterns.process`, `examples.advanced_patterns.process`, `examples.advanced_patterns.process`
- **stream**: `examples.advanced_patterns.stream`, `streamware.components.curllm.stream`, `streamware.components.discord.stream`, `streamware.components.email.stream`, `streamware.components.file.stream`
- **demo**: `examples.automation.mouse_control.demo`, `examples.communication.slack_bot.demo`, `examples.data-pipelines.api_to_database.demo`, `examples.media-processing.image_analysis.demo`
- **sendmessage**: `examples.communication.slack_bot.send_message`, `streamware.components.discord._send_message`, `streamware.components.slack._send_message`, `streamware.components.teams._send_message`, `streamware.components.teams._send_message`
- **chat**: `examples.llm-ai.chat_assistant.chat`, `streamware.components.llm._chat`
- **transcribe**: `examples.media-processing.audio_transcription.transcribe`, `streamware.components.media.transcribe`
- **describeimage**: `examples.media-processing.image_analysis.describe_image`, `streamware.components.media._describe_image`
- **onconnect**: `examples.media-processing.mqtt_integration.on_connect`, `examples.media-processing.mqtt_integration._on_connect`, `streamware.realtime_visualizer.on_connect`
- **onmessage**: `examples.media-processing.mqtt_integration.on_message`, `examples.media-processing.mqtt_integration._on_message`, `examples.media-processing.mqtt_integration.on_message`
- **init**: `examples.media-processing.mqtt_integration.__init__`, `examples.network.security_pipeline.__init__`, `projects.video-captioning.video_captioning_complete.__init__`, `scripts.atomize_module.__init__`, `streamware.analysis_exporter.__init__`
- **start**: `examples.media-processing.mqtt_integration.start`, `projects.video-captioning.video_captioning_complete.start`, `streamware.components.service._start`, `streamware.fast_capture.start`, `streamware.parallel_processor.start`
- **triggeralert**: `examples.media-processing.mqtt_integration._trigger_alert`, `streamware.quick_cli._trigger_alert`
- **sendwebhook**: `examples.media-processing.mqtt_integration.send_webhook`, `streamware.components.discord._send_webhook`, `streamware.components.live_narrator._send_webhook`, `streamware.components.teams._send_webhook`
- **signalhandler**: `examples.media-processing.screen_monitor.signal_handler`, `examples.media-processing.stream_analysis.signal_handler`

## ⚠️ Legacy Code Patterns


### Print Debug (2240 occurrences)
- `examples/advanced_patterns.py:23`
- `examples/advanced_patterns.py:36`
- `examples/advanced_patterns.py:44`
- `examples/advanced_patterns.py:56`
- `examples/advanced_patterns.py:68`
- ... and 2235 more

### Bare Except (52 occurrences)
- `scripts/analyze_dependencies.py:178`
- `scripts/analyze_dependencies.py:184`
- `scripts/analyze_dependencies.py:250`
- `scripts/analyze_dependencies.py:297`
- `streamware/analysis_exporter.py:160`
- ... and 47 more

### Old String Format (6 occurrences)
- `scripts/atomize_module.py:14`
- `streamware/cli.py:140`
- `streamware/context_builder.py:8`
- `streamware/context_builder.py:370`
- `streamware/diagnostics.py:110`
- ... and 1 more

### Type Comments (1 occurrences)
- `streamware/frame_optimizer.py:36`

## 🗑️ Potentially Unused Imports

Found unused imports in **105** files:

- `streamware/components/__init__.py`: `execute_bql`, `optimize_command`, `TrackingComponent`, `dictate`, `generate_caption`
  - ... and 121 more
- `examples/media-processing/smart_security_system.py`: `send_alert`, `generate_report`, `flow`, `detect_motion`, `log_event`
  - ... and 3 more
- `streamware/components/live_narrator.py`: `json`, `ANALYSIS_PRESETS`, `MOTION_PRESETS`, `Callable`, `threading`
  - ... and 3 more
- `examples_advanced_communication.py`: `join`, `timedelta`, `datetime`, `asyncio`, `multicast`
  - ... and 2 more
- `streamware/components/postgres.py`: `sql`, `json`, `create_engine`, `text`, `MetaData`
  - ... and 2 more
- `streamware/components/voice.py`: `pyaudio`, `Path`, `annotations`, `speech_recognition`, `sounddevice`
  - ... and 1 more
- `streamware/context_builder.py`: `Any`, `Direction`, `FrameDelta`, `Enum`, `Optional`
  - ... and 1 more
- `streamware/dsl_visualizer.py`: `math`, `dataclass`, `EventType`, `time`, `FrameDelta`
  - ... and 1 more
- `streamware/realtime_visualizer.py`: `asdict`, `Any`, `urllib`, `Callable`, `MediaPlayer`
  - ... and 1 more
- `test_communication.py`: `ComponentError`, `MagicMock`, `json`, `flow`, `multicast`
  - ... and 1 more

## 💡 Recommendations

2. **Consolidate duplicate code** - Extract common functionality into shared utilities
3. **Replace print statements** - Use `logging` module for better control
4. **Avoid bare except** - Catch specific exceptions