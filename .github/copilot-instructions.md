<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->
- [x] Verify that the copilot-instructions.md file in the .github directory is created.

- [x] Clarify Project Requirements
	<!-- Python agentic framework for Google Drive PDF search and RadiologyAssistant.nl search -->

- [x] Scaffold the Project
	<!-- Created complete project structure with all necessary files:
	- requirements.txt with all dependencies
	- config.py for configuration management
	- google_drive_tool.py for Google Drive integration
	- radiology_search_tool.py for web scraping
	- agentic_framework.py for AI agent coordination
	- main.py as application entry point
	- setup_guide.py with instructions
	- README.md with documentation
	- .env.example for environment setup
	-->

- [x] Customize the Project
	<!-- Project already customized with specific agentic framework implementation:
	- Google Drive API integration with OAuth authentication
	- PDF content extraction capabilities
	- RadiologyAssistant.nl web scraping
	- LangChain agents for intelligent coordination
	- Natural language query processing
	- Complete error handling and logging
	-->

- [x] Install Required Extensions
	<!-- No specific VS Code extensions required for this Python project -->

- [x] Compile the Project
	<!--
	Verify that all previous steps have been completed.
	Install any missing dependencies.
	Run diagnostics and resolve any issues.
	Check for markdown files in project folder for relevant instructions on how to do this.
	-->

- [x] Create and Run Task
	<!--
	Verify that all previous steps has been completed.
	Check https://code.visualstudio.com/docs/debugtest/tasks to determine if the project needs a task. If so, use the create_and_run_task to create and launch a task based on package.json, README.md, and project structure.
	Skip this step otherwise.
	 -->

- [ ] Launch the Project
	<!--
	Verify that all previous steps have been completed.
	Prompt user for debug mode, launch only if confirmed.
	 -->

- [ ] Ensure Documentation is Complete
	<!--
	Verify that all previous steps have been completed.
	Verify that README.md and the copilot-instructions.md file in the .github directory exists and contains current project information.
	Clean up the copilot-instructions.md file in the .github directory by removing all HTML comments.
	 -->

## Project Details
This is an agentic framework that:
- Searches Google Drive folders based on user prompts
- Reads PDF content from selected folders
- Searches RadiologyAssistant.nl for relevant medical content
- Uses LangChain agents to coordinate multiple tools
- Provides comprehensive responses combining both sources