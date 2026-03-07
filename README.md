# MudletQ - Amazon Q Mudlet Client Integration

An open-source Lua integration bringing the Amazon Q AI assistant into the Mudlet MUD gaming client, utilizing declarative configurations, custom installers, and unit test suites.

# Overview
Multi-User Dungeon (MUD) clients run in real time and require fast, dynamic reactions. Traditional scripts are static and unable to help players write custom triggers or explain game worlds. `MudletQ` solves this by embedding the Amazon Q AI assistant directly into the Mudlet client. Written in Lua, it handles user prompts, configures AWS regions and profiles, and triggers installers, providing real-time AI assistance inside game clients.

# Core Engineering Highlights
* **Native Mudlet Integration**: Establishes Lua event bindings (`main/amazon_q_main.lua`) to capture client events and display AI assistant outputs.
* **Lua Test Runner**: Includes test suites (`tests/test_amazon_q.lua`) to verify connection integrity and API payload structures.
* **Declarative Module Schema**: Defines configuration schemas (`module.json`) mapping AWS regions, profiles, and logging levels.
* **Automated Installer**: Implements custom installer scripts (`installer/amazon_q_installer.lua`) that configure dependencies.

# Tech Stack & Engineering Rationale
* **Lua** -> High-performance, low-overhead scripting language native to the Mudlet engine.
* **AWS SDK & Amazon Q** -> Provides cloud-hosted AI developer tools and assistants.
* **JSON Schema** -> Standard configuration format compatible with package managers.

# Future Expansion
* **Dynamic Triggers Generator**: Allow Amazon Q to generate and register new Lua client scripts dynamically.
* **Local LLM Fallback**: Add local LLM routers to support offline client assistance.

# Developer Notes
This integration was designed to explore AI tools in legacy software environments, focusing on building structured configuration managers to connect Lua runtimes with cloud services.
