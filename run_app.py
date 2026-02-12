#!/usr/bin/env python3
"""
======================================================================================
Run script for Smart AI Resume Analyzer
======================================================================================

PURPOSE:
    - Entry point for the entire application
    - Handles automatic Chromedriver setup for web scraping functionality
    - Launches the Streamlit web application interface

DEPENDENCIES:
    - os: For file and directory operations
    - sys: For system-specific parameters and functions
    - subprocess: For running system commands and external processes
    - platform: For detecting the operating system

WORKFLOW:
    1. Detects the operating system (Windows/Linux/Mac)
    2. Runs the Chromedriver setup script to ensure web scraping tools are available
    3. Launches the main Streamlit application
    4. Handles errors gracefully with user-friendly messages
"""

import os
import sys
import subprocess
import platform

def main():
    """
    Main function to orchestrate application startup
    
    OPERATION FLOW:
    1. Prints startup message to console
    2. Locates and executes the Chromedriver setup script (setup_chromedriver.py)
    3. Runs setup silently (redirects output to null) to avoid cluttering the console
    4. Continues even if setup fails (fails gracefully)
    5. Locates and launches the main Streamlit application (app.py)
    6. Handles exceptions and provides meaningful error messages
    
    ERROR HANDLING:
    - If setup script fails: Continues with application startup
    - If app.py not found: Exits with error message
    - Any runtime errors: Caught and displayed to user
    
    RETURNS:
        None (runs Streamlit server which blocks indefinitely)
    """
    print("Starting Smart AI Resume Analyzer...")
    
    # STEP 1: Locate Chromedriver setup script
    # ==========================================
    # The setup_chromedriver.py file handles downloading and installing the correct Chromedriver
    # This is essential for the LinkedIn scraper (jobs/linkedin_scraper.py) to work properly
    setup_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "setup_chromedriver.py")
    
    if os.path.exists(setup_script):
        try:
            # Run the setup script with output redirected to /dev/null
            # This prevents console spam but still allows the setup to complete
            # We suppress output because the user doesn't need to see Chromedriver download logs
            with open(os.devnull, 'w') as devnull:
                subprocess.run(
                    [sys.executable, setup_script],
                    stdout=devnull,  # Redirect standard output
                    stderr=devnull   # Redirect error output
                )
        except Exception:
            # Silently continue even if setup fails
            # The application can still run without Chromedriver, just some features won't work
            pass
    
    # STEP 2: Launch the Streamlit application
    # =========================================
    # Streamlit will start a web server on localhost:8501 that serves the resume analyzer interface
    print("Starting application...")
    app_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")
    
    if os.path.exists(app_script):
        try:
            # Use subprocess to run streamlit with the main app.py file
            # The "-m streamlit" flag tells Python to execute the streamlit module
            # "run" command tells streamlit to run an application
            subprocess.run([sys.executable, "-m", "streamlit", "run", app_script])
        except Exception as e:
            print(f"Error starting application: {str(e)}")
            sys.exit(1)
    else:
        print(f"Application script not found at {app_script}")
        sys.exit(1)

if __name__ == "__main__":
    main() 