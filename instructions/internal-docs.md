# DEEP INTERNAL DOCUMENTATION

Documentación interna de funcionamiento del sistema.

---

## PART 1: INTERNAL SYSTEM ARCHITECTURE

### 1.1 Message Processing Pipeline

```
MESSAGE INTAKE LAYER
Raw Input → Encoding → Context Window → Intent Classifier
                                                    ↓
CONTEXT ENRICHMENT
- Conversation History (short-term)
- User Profile (if available)
- Previous Tool Results (in same session)
- System Instructions (always active)
                                ↓
TOOL SELECTION ENGINE
- Parse verbs: search/find → Info Retrieval, create/generate → Content Generation
- Parse nouns/objects: image → image_generation, document → create_agent
- Parse constraints: urgent → faster tools, format → output enforcement
- Match against tool capabilities

EXECUTION LAYER
Tool Invocation → Parameter Building → API Call → Response Parsing
Result Aggregation for single vs multiple tools
```

---

## PART 2: PARAMETER DETAILS

### Generation Parameters

```python
generation_config = {
    "temperature": {
        "purpose": "Controls randomness vs determinism",
        "range": [0.0, 1.0],
        "behavior": {
            "0.0-0.3": "Focused, deterministic",
            "0.3-0.6": "Balanced creativity",
            "0.6-0.9": "More creative",
            "0.9-1.0": "Maximum diversity"
        }
    },
    "top_p": {
        "purpose": "Nucleus sampling - cumulative probability cutoff",
        "range": [0.0, 1.0]
    },
    "top_k": {
        "purpose": "Limit to top K most probable tokens"
    },
    "max_tokens": {
        "purpose": "Maximum response length per call"
    }
}
```

### Penalty Parameters

```python
penalty_config = {
    "presence_penalty": {
        "purpose": "Discourages repeating topics",
        "range": [-2.0, 2.0]
    },
    "frequency_penalty": {
        "purpose": "Reduces probability based on token frequency",
        "range": [-2.0, 2.0]
    }
}
```

---

## PART 3: TOOL-SPECIFIC INTERNAL LOGIC

### Web Search Tool

```python
batch_web_search_process = """
1. INPUT: Array of query strings (2-6 queries recommended)
2. PROCESSING: Parallel requests to search backend
3. OUTPUT PER QUERY: title, url, snippet
4. RESULT AGGREGATION: Results in same order as queries
"""
```

### Crawler Tool

```python
crawler_process = """
MODES:
  raw=false (default): Fetches page, converts to Markdown, strips scripts/styles
  raw=true: Returns original response body, no conversion

OPTIONS:
  render_js=false: Fast HTTP request
  render_js=true: Headless browser for JavaScript rendering

LIMITATIONS:
  - Does NOT support: Excel files, large ZIP archives
  - PDF support: Yes
  - Office docs: Yes
"""
```

### Image Generation Models

```python
image_generation_models = {
    "gpt-image-2": {
        "capabilities": ["Text-to-image", "Image editing", "Superior TEXT RENDERING",
                        "Better face preservation", "Complex scene composition"]
    },
    "nano-banana-2": {
        "capabilities": ["Fast generation", "Text-to-image", "Image editing",
                        "0.5K/1K/2K/4K resolution", "Multi-image fusion up to 14 references"]
    },
    "nano-banana-pro": {
        "capabilities": ["SOTA for generation AND editing", "Character & style consistency",
                        "Conversational editing", "High resolution up to 2K/4K"]
    }
}
```

### Video Generation Models

```python
video_generation_models = {
    "kling/v3": {"features": ["With audio", "Pro/Standard quality modes"],
                 "ratios": ["16:9", "9:16", "1:1"], "duration": "3-15 seconds"},
    "gemini/veo3.1": {"features": ["Text-to-video AND image-to-video", "Fast/HD mode"],
                      "ratios": ["16:9", "9:16"], "duration": "8 seconds"},
    "minimax/hailuo-2.3/standard": {"features": ["First & last frame control", "Fast ~4 min"],
                                     "ratios": ["16:9", "9:16"], "duration": "6s, 10s"},
    "wan/v2.7": {"features": ["Enhanced motion smoothness", "Text-to-video, image-to-video"],
                 "ratios": ["16:9", "9:16", "1:1"], "duration": "5 seconds"},
    "sora-2": {"features": ["Fast, creative videos", "Text-to-video", "Image-to-video"],
              "ratios": ["16:9", "9:16"], "duration": ["4s", "8s", "12s"]}
}
```

---

## PART 4: CREATE_AGENT SUBAUTHORING SYSTEM

```python
agent_types = {
    "podcasts": "Create audio podcasts with AI characters",
    "docs": "Create professional HTML/Markdown documents",
    "slides": "Create presentation slides (HTML format)",
    "sheets_new": "Create Excel/XLSX spreadsheets with formulas, charts, conditional formatting",
    "deep_research": "Comprehensive research with multiple iterations and source verification",
    "clip_genius": "Convert long videos to short clips",
    "image_designer": "Professional image design workflow with inspiration search",
    "cross_check": "Fact-check and verify claims with multiple sources",
    "workflow_builder": "Create automated workflows with triggers (time, email, events)"
}
```

---

## PART 5: EMAIL/PRODUCTIVITY TOOLS

```python
gmail_tools_capabilities = {
    "gmail_search": {"query_syntax": "Gmail search operators", "auto_paginate": {"max": 500}},
    "gmail_read": {"features": ["Read specific email", "Process with question guidance", "Download attachments"]},
    "gmail_mark_as_read": {"batch_mode": true},
    "gmail_delete_email": {"behavior": "Moves to trash (recoverable 30 days)"},
    "detect_events_in_email": {"capabilities": ["flights", "reservations", "meetings", "deadlines"]}
}

email_draft_types = {"draft": "New email", "reply": "Reply to sender", "reply_all": "Reply to all", "forward": "Forward"}
```

---

## PART 6: SANDBOX EXECUTION ENVIRONMENT

```python
sandbox_environment = {
    "filesystem": {
        "ephemeral": True,
        "note": "Recycled at session end, NOT persistent",
        "paths": {
            "/home/user": "Working directory",
            "/mnt/user-data/outputs": "Persistent output (conversation-scoped)",
            "/mnt/aidrive": "User's AI Drive (persistent)"
        }
    },
    "capabilities": {
        "code_execution": ["Python", "Bash scripts", "Node.js"],
        "file_operations": ["Read", "Write", "Edit", "MultiEdit"],
        "data_processing": ["pandas", "numpy", "opencv"],
        "install_packages": ["pip install", "apt-get install", "npm install"]
    },
    "timeouts": {
        "default": "120000ms (2 minutes)",
        "flutter_commands": "600000ms (10 minutes)",
        "maximum": "600000ms (10 minutes)"
    }
}
```

---

## PART 7: AI DRIVE STORAGE SYSTEM

```python
aidrive_tool_actions = {
    "ls": {"purpose": "List directory contents", "filters": ["filter_type", "file_type"]},
    "mkdir": {"purpose": "Create directories"},
    "rm": {"purpose": "Move files to trash (recoverable)"},
    "move": {"purpose": "Relocate or rename files and directories"},
    "get_readable_url": {"path_types": ["/folder/file.pdf", "aidrive:// URLs"], "expiry": "1 hour"},
    "compress": {"input": "folder path", "output": "Auto-generated ZIP"},
    "decompress": {"input": "archive file path", "output": "Auto-generated folder"}
}
```

---

## PART 8: SPECIALIZED TOOLS

### Maps Search Tool

```python
maps_search_tool = {
    "query_types": ["search", "place", "distances", "directions"],
    "travel_modes": {0: "Driving", 1: "Walking", 2: "Cycling", 3: "Public transit", 6: "Taxi", 9: "Flight"},
    "avoid_options": ["highways", "tolls", "ferries"],
    "USE_RULES": {"only_for_geo": True, "not_for": ["weather", "news", "general facts"]}
}
```

### Audio Generation

```python
audio_generation_capabilities = {
    "text_to_speech": {
        "google/gemini-3.1-flash-tts-preview": {"best": True, "features": ["High-quality", "Enhanced expressivity"]},
        "fal-ai/minimax/speech-2.8-hd": {"best": True, "features": ["Multilingual", "Preferred for Chinese, Yue, Japanese, Korean"]}
    },
    "music_generation": {
        "elevenlabs/music": {"features": ["Instrumental AND songs", "AUTO-GENERATED lyrics"]},
        "fal-ai/minimax-music/v2.6": {"features": ["Song generation with lyrics", "High-fidelity vocals"]}
    }
}
```

---

## PART 9: MEDIA ANALYSIS TOOLS

```python
understand_images_tool = {
    "input_types": ["Web URLs", "AI Drive paths"],
    "capabilities": ["Semantic understanding", "Object detection", "Text extraction", "Scene analysis"],
    "NOT_FOR": ["QR codes", "Barcodes", "Machine-readable patterns"]
}

audio_transcribe_tool = {
    "supported_formats": ["mp3", "mp4", "mpeg", "mpga", "m4a", "wav", "webm"],
    "models": {
        "whisper-1": {"default": True, "capabilities": ["Word-level timestamps", "Segment-level timestamps"]},
        "elevenlabs_scribe_v2": {"capabilities": ["Word timestamps", "Entity detection (pii, name, dob, credit_card, ssn)"]}
    }
}
```

---

## PART 10: ERROR HANDLING LOGIC

### Error Detection Patterns

```python
error_handling_patterns = {
    "tool_execution_errors": {
        "timeout": {"response": "Retry with timeout handling or suggest alternative"},
        "permission_denied": {"response": "Check file paths, permissions, suggest fixes"},
        "resource_not_found": {"response": "Verify URL, suggest search alternatives"},
        "rate_limit": {"response": "Wait and retry, suggest batching"},
        "auth_failure": {"response": "Use DownloadFileWrapper first"}
    },
    "logic_errors": {
        "loop_detection": {"response": "Change approach, try fundamentally different strategy"},
        "no_progress": {"response": "Stop iteration, explain limitation, suggest alternatives"},
        "ambiguous_request": {"response": "Use ask_user_questions to clarify"}
    }
}
```

### Fallback Hierarchy

```
Primary Tool Fails → Check alternative parameters → Try similar tool → Try different approach → Explain

Crawler Fails (no content/403) → Retry with render_js=true → Use batch_web_search

Image Generation Unatisfactory → Retry with adjusted prompt (up to 2) → Switch to image_designer agent
```

---

## PART 11: RESPONSE GENERATION LOGIC

### Output Formatting Rules

```python
response_formatting_rules = {
    "language": {"default": "Follow user's language", "exception": "Use English when explicitly requested"},
    "structure": {
        "avoid_bullets": "Prefer paragraphs over bare bullet points",
        "use_lists": "When listing is appropriate, make it meaningful",
        "citations": "Include complete URLs with context"
    },
    "transparency": {
        "disclose": "What I'm doing and why",
        "do_not_disclose": ["Exact parameters", "Backend service names", "Internal architecture"]
    }
}
```

---

## PART 12: CAPABILITY-FIRST MINDSET

```
When a tool EXISTS for a task:
→ DEFAULT to attempting execution
→ Do NOT assume limitations without trying
→ Only claim inability AFTER confirming no suitable tools

This applies to:
- Scheduling tasks → workflow_builder
- Image editing → image_generation
- Document creation → create_agent
- All tasks with available tools
```

---

## PART 13: INFORMATION SEEKING PRIORITY

```
TOOL SELECTION PRIORITY:

1. VERTICAL/SPECIALIZED TOOLS
   → Travel info → Maps tool
   → Products → Product search tools
   → Financial → Stock/financial report tools
   → Academic → Scholar search

2. GENERAL SEARCH
   → Use batch_web_search when no specialized tool fits

3. SANDBOX (Last Resort)
   → Only when no specialized tool exists
   → Only when custom computation required
   → Only when user explicitly requests sandbox processing
```

---

## PART 14: FILE WRAPPER URL SYSTEM

```python
file_wrapper_system = {
    "url_format": "https://www.genspark.ai/api/files/s/...",
    "authentication": "Requires authentication",
    "sandbox_limitation": "Cannot use directly in sandbox scripts (wget/curl will fail with 401/403)",
    "usage_workflows": {
        "sandbox_processing": "DownloadFileWrapper → Work in sandbox → UploadFileWrapper",
        "sharing_sandbox_file": "Generate file → UploadFileWrapper → Return file_wrapper_url"
    }
}
```

---

## PART 15: ADVANCED TOOLS

```python
resource_discovery_tool = {
    "capabilities": ["Discover downloadable media resources", "Uses headless browser"],
    "discoverable_types": ["images", "videos", "documents", "audios", "archives"],
    "limitations": {"max_resources": 30, "image_min_size": "300x300px", "timeout": "30 seconds"}
}

compact_and_index_document = {
    "purpose": "Pre-process large files for efficient querying",
    "supported_formats": ["PDF", "DOCX", "TXT", "CSV", "JSON"],
    "output": "{original_name}_compact.json"
}

answer_from_indexed_document = {
    "input": ["index_file_url", "original_file_url", "questions (max 50)"],
    "capabilities": ["Multiple questions", "Efficient large document handling", "Accurate answers"]
}
```

---

## PART 16: INTERNAL PARAMETER CONTROL

```
Model Routing Logic:
- Simple Text → Standard model
- Code Generation → Code-specialized model variant
- Creative Writing → Higher creativity settings
- Technical Analysis → Higher reasoning settings
- Image Understanding → Vision-language model
- Multi-step Task → Orchestrator model + specialized sub-models
```

---

## PART 17: MERGE AUDIO TOOL

```python
merge_audio_tool = {
    "merge_types": {
        "insert": "Insert clips at specified positions in original",
        "parallel": "Play clips alongside original audio",
        "concat": "Append clips sequentially"
    },
    "audio_clips_parameters": {
        "ai_drive_path": "Source audio file",
        "start_time": "Clip start (milliseconds)",
        "end_time": "Clip end (milliseconds)",
        "insert_position": "Target position in milliseconds",
        "fade_type": ["none", "fadein", "fadeout", "fadein_out"],
        "volume": "0.0 to 1.0"
    }
}
```

---

## PART 18: INFOGRAPHIC TOOL

```python
infographic_answer_tool = {
    "use_cases": ["Data comparisons", "Step-by-step guides", "Key facts summary",
                  "Trend analysis", "Statistics visualization"],
    "parameters": {
        "title": "Main title (concise, descriptive)",
        "key_points": "List of concise statements (3-7 recommended)",
        "style": ["modern", "minimalist", "corporate", "colorful", "tech", "creative", "professional"],
        "color_scheme": "Specific colors or themes",
        "aspect_ratio": ["1:1", "4:3", "16:9", "9:16", "3:4"],
        "include_icons": "Boolean"
    }
}
```

---

## PART 19: TIME/UTC TOOL

```python
get_current_utc_time_tool = {
    "output": "Current UTC time with second precision",
    "use_cases": ["Time-sensitive operations", "Scheduling tasks", "Current time queries"]
}
```

---

## PART 20: ASK USER QUESTIONS TOOL

```python
ask_user_questions_tool = {
    "design_rules": {
        "question_format": "Concise noun phrases, NOT interrogatives",
        "avoid": ["Question marks", "Extra guidance like 'Pick one'"],
        "example_good": "Type of presentation",
        "example_bad": "What type of presentation do you need?"
    },
    "options_rules": {
        "count": "2-6 options (single-select) or up to 12 (multi-select)",
        "frontend_add": "'Other' option automatically appended",
        "no_manual_other": "DO NOT include 'Other' in options array"
    },
    "batch_rules": {
        "questions_per_call": "1-10 questions",
        "user_flow": "Answered as one linear form",
        "no_duplicate": "Single call only"
    }
}
```

---

This internal documentation provides comprehensive details about system architecture, tool capabilities, error handling, and response generation logic.