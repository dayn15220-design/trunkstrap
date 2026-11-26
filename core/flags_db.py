# -*- coding: utf-8 -*-
"""core/flags_db.py — FastFlags database.

Sections:
  FLAGS         — verified allowlist (Roblox client, Sept 2025 allowlist,
                  cross-checked with the Sober documentation). These WORK.
  EXPERIMENTAL  — flags outside the allowlist. The client ignores them unless
                  the allowlist changes; kept for testing.
Spec format: (name, type, category, description, extra)
  type: bool | int | choice ; extra: (min,max) for int, [options] for choice."""

FLAGS = [
    # ── Geometry ──
    ("DFIntCSGLevelOfDetailSwitchingDistance", "int", "Geometry",
     "CSG model LOD switching distance in studs", (0, 1000)),
    ("DFIntCSGLevelOfDetailSwitchingDistanceL12", "int", "Geometry",
     "LOD distance for graphics levels 1-2", (0, 1000)),
    ("DFIntCSGLevelOfDetailSwitchingDistanceL23", "int", "Geometry",
     "LOD distance for graphics levels 2-3", (0, 1000)),
    ("DFIntCSGLevelOfDetailSwitchingDistanceL34", "int", "Geometry",
     "LOD distance for graphics levels 3-4", (0, 1000)),
    # ── Rendering ──
    ("DFFlagTextureQualityOverrideEnabled", "bool", "Rendering",
     "Enable texture quality override (required for the next flag)", None),
    ("DFIntTextureQualityOverride", "int", "Rendering",
     "Texture quality 0-3 (0 = lowest, 3 = highest)", (0, 3)),
    ("FIntDebugForceMSAASamples", "choice", "Rendering",
     "Force MSAA anti-aliasing sample rate", [1, 2, 4]),
    ("DFIntDebugFRMQualityLevelOverride", "int", "Rendering",
     "Force graphics quality level 0-21. Also locks render distance — the "
     "in-game slider stops affecting it", (0, 21)),
    ("FIntFRMMaxGrassDistance", "int", "Rendering",
     "Max grass render distance in studs", (0, 1000)),
    ("FIntFRMMinGrassDistance", "int", "Rendering",
     "Min grass render distance in studs", (0, 1000)),
    ("DFFlagDebugPauseVoxelizer", "bool", "Rendering",
     "Disable voxel lighting (saves GPU on weak machines)", None),
    ("FFlagDebugSkyGray", "bool", "Rendering",
     "Gray skybox, removes atmospheric stars", None),
    # ── Renderer API ──
    ("FFlagDebugGraphicsPreferVulkan", "bool", "Renderer API",
     "Prefer Vulkan rendering (Sober default)", None),
    ("FFlagDebugGraphicsPreferOpenGL", "bool", "Renderer API",
     "Prefer OpenGL rendering (OutOfMemory crash workaround)", None),
    # ── UI ──
    ("FIntGrassMovementReducedMotionFactor", "bool", "UI",
     "Reduce grass movement animation", None),
]

EXPERIMENTAL = [
    # ── Experimental: OUTSIDE the allowlist — client ignores these
    #    unless Roblox changes the allowlist. Kept for testing. ──
    ("DFFlagDebugRenderForceTechnologyVoxel", "bool", "Experimental",
     "Force voxel render technology (outside allowlist)", None),
    ("FIntRenderShadowIntensity", "int", "Experimental",
     "Shadow intensity 0-100, 0 disables shadows (outside allowlist)", (0, 100)),
]

# Built-in profiles (applied to config + GBS FramerateCap)
PRESETS = {
    "Balanced": {
        "graphics_optimization_mode": "balanced",
        "enable_gamemode": True,
        "fflags": {},
        "framerate_cap": 240,
    },
    "Competitive FPS": {
        "graphics_optimization_mode": "performance",
        "enable_gamemode": True,
        "fflags": {
            "DFIntDebugFRMQualityLevelOverride": 1,
            "DFFlagDebugPauseVoxelizer": True,
            "FFlagDebugSkyGray": True,
        },
        "framerate_cap": 480,
    },
    "Stock": {
        "graphics_optimization_mode": "balanced",
        "enable_gamemode": False,
        "fflags": {},
        "framerate_cap": 240,
    },
}
