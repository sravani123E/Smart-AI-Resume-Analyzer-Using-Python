#!/usr/bin/env python3
"""
======================================================================================
Chromedriver Setup and Installation Script
======================================================================================

PURPOSE:
    - Automatically detects the version of Chrome/Chromium installed on the system
    - Downloads the matching Chromedriver version from Google's servers
    - Installs Chromedriver to a system directory
    - Adds Chromedriver to PATH so it can be found by the LinkedIn scraper

WHY THIS MATTERS:
    The LinkedIn scraper (jobs/linkedin_scraper.py) uses Selenium with Chromedriver
    to automate browser tasks. The Chromedriver version MUST match the Chrome browser
    version, or web automation will fail. This script ensures compatibility.

DEPENDENCIES:
    - os: File operations
    - sys: System parameters
    - subprocess: Run system commands
    - platform: Detect OS (Windows/Linux/Mac)
    - tempfile: Create temporary directories
    - zipfile: Extract Chromedriver archives
    - shutil: Copy files
    - urllib.request: Download files from the internet

GLOBAL BEHAVIOR:
    - Works on Windows, Linux, and macOS
    - Handles Chrome detection on each OS differently
    - Downloads from https://chromedriver.storage.googleapis.com/
    - Installs to user-specific directory (no admin needed)
    - Updates PATH environment variable for current session
"""

import os
import sys
import subprocess
import platform
import tempfile
import zipfile
import shutil
from urllib.request import urlretrieve

def get_chrome_version():
    """
    Automatically detect the Chrome/Chromium version installed on the system.
    
    DETECTION LOGIC:
    1. Identifies the operating system (Windows/Linux/Mac)
    2. Searches for Chrome executable in common installation locations
    3. Extracts the version number using system-specific methods:
       - Windows: Uses WMIC command or --version flag
       - Linux/Mac: Uses --version flag on Chrome binary
    4. Parses the version output to extract MAJOR version number (e.g., "120" from "120.0.6099.109")
    5. Falls back to manual user input if auto-detection fails
    6. Defaults to version "120" if all else fails
    
    OS-SPECIFIC BEHAVIOR:
    - Windows: Checks Program Files (x86 and x64) and AppData directories
    - Linux: Checks /usr/bin for google-chrome, chromium, chromium-browser
    - macOS: Similar to Linux but in /usr/bin
    
    ERROR HANDLING:
    - If Chrome not found: Prompts user to enter version manually
    - If user doesn't enter version: Defaults to "120"
    - Continues regardless of detection success (graceful degradation)
    
    RETURNS:
        str: Major version number as a string (e.g., "120")
    """
    system = platform.system()
    
    if system == "Windows":
        # ===========================================================================
        # WINDOWS CHROME DETECTION
        # ===========================================================================
        # Windows can have Chrome in multiple locations - check all common paths
        try:
            # List of possible Chrome installation paths on Windows
            chrome_paths = [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                r"C:\Users\%USERNAME%\AppData\Local\Google\Chrome\Application\chrome.exe"
            ]
            
            # Iterate through each possible path
            for path in chrome_paths:
                # Expand environment variables like %USERNAME% to actual values
                expanded_path = os.path.expandvars(path)
                
                if os.path.exists(expanded_path):
                    # METHOD 1: Try using Windows Management Instrumentation Command (WMIC)
                    # WMIC can extract file version info from Windows executable files
                    try:
                        # The wmic command queries file version metadata
                        output = subprocess.check_output(
                            ['wmic', 'datafile', 'where', f'name="{expanded_path.replace("\\", "\\\\")}"', 'get', 'Version', '/value'],
                            stderr=subprocess.STDOUT
                        )
                        version_str = output.decode('utf-8').strip()
                        
                        # Parse the output (format: "Version=120.0.6099.109")
                        if "Version=" in version_str:
                            # Extract major version (first part before first dot)
                            version = version_str.split('=')[1].split('.')[0]
                            return version
                    except:
                        # WMIC failed, try alternative method
                        pass
                    
                    # METHOD 2: Run Chrome with --version flag (fallback)
                    try:
                        # Running "chrome.exe --version" prints version to stdout
                        output = subprocess.check_output([expanded_path, '--version'], stderr=subprocess.STDOUT)
                        # Output format: "Google Chrome 120.0.6099.109"
                        # Extract major version from the output string
                        version = output.decode('utf-8').strip().split()[-1].split('.')[0]
                        return version
                    except:
                        # This path's Chrome is faulty, try next path
                        pass
        except Exception as e:
            print(f"Could not determine Chrome version on Windows: {str(e)}")
    else:
        # ===========================================================================
        # LINUX/MAC CHROME DETECTION
        # ===========================================================================
        # On Unix-like systems, Chrome is usually in /usr/bin with various possible names
        try:
            # List of Chrome/Chromium binary names (tries most common first)
            for binary in ['/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser']:
                if os.path.exists(binary):
                    # Run the Chrome binary with --version to get version info
                    version = subprocess.check_output([binary, '--version'], stderr=subprocess.STDOUT)
                    # Output format: "Google Chrome 120.0.6099.109"
                    # Extract major version
                    version = version.decode('utf-8').strip().split()[-1].split('.')[0]
                    return version
        except Exception as e:
            print(f"Could not determine Chrome version: {str(e)}")
    
    # ===========================================================================
    # FALLBACK: MANUAL USER INPUT
    # ===========================================================================
    # If automated detection failed completely, ask the user
    print("Could not automatically detect Chrome version.")
    try:
        user_version = input("Please enter your Chrome version (e.g., 120): ")
        # Only accept if input is a valid number
        if user_version.isdigit():
            return user_version
    except:
        pass
    
    # ===========================================================================
    # LAST RESORT: DEFAULT VERSION
    # ===========================================================================
    # If user didn't provide valid input, use a recent stable version
    print("Using default Chrome version 120.")
    return "120"

def download_chromedriver(version):
    """
    Download and install Chromedriver matching the specified Chrome version.
    
    OPERATION FLOW:
    1. Determine platform-specific filename (win32, linux64, or mac64)
    2. Map Chrome version to compatible Chromedriver version using version_map
    3. Construct download URL from Google's Chromedriver storage
    4. Download the Chromedriver ZIP file to a temporary directory
    5. Extract the ZIP archive
    6. Move Chromedriver to a permanent installation directory
    7. Set executable permissions on Unix-like systems
    8. Test that Chromedriver is working
    9. Clean up temporary files
    
    PLATFORM-SPECIFIC INSTALL LOCATIONS:
    - Windows: {LOCALAPPDATA}\ChromeDriver\ (usually C:\Users\{user}\AppData\Local\ChromeDriver\)
    - Linux/Mac: ~/.chromedriver/ (user's home directory)
    
    DISTRIBUTION:
    - All versions downloaded from: https://chromedriver.storage.googleapis.com/
    - Archive format: chromedriver_{platform}.zip containing single executable
    
    PARAMETERS:
        version (str): Major Chrome version number (e.g., "120")
    
    RETURNS:
        str: Full path to installed Chromedriver executable, or None if failed
    
    ERROR HANDLING:
    - If version not in version_map: Uses latest version as fallback
    - If download fails: Returns None and prints error
    - Creates install directory if it doesn't exist
    - Cleans up temporary files even if installation fails
    """
    
    # ===========================================================================
    # STEP 1: DETERMINE PLATFORM
    # ===========================================================================
    system = platform.system()
    
    # Map system names to Chromedriver distribution names
    if system == "Linux":
        platform_name = "linux64"
    elif system == "Darwin":
        platform_name = "mac64"
    elif system == "Windows":
        platform_name = "win32"
    else:
        print(f"Unsupported platform: {system}")
        return None
    
    # ===========================================================================
    # STEP 2: MAP CHROME VERSION TO CHROMEDRIVER VERSION
    # ===========================================================================
    # Each Chrome version requires a specific Chromedriver version
    # This mapping is maintained by the Chromium project
    # Source: https://chromedriver.chromium.org/downloads
    version_map = {
        "120": "120.0.6099.109",  # Chrome version 120 -> Chromedriver 120.0.6099.109
        "119": "119.0.6045.105",
        "118": "118.0.5993.70",
        "117": "117.0.5938.149",
        "116": "116.0.5845.96",
        "115": "115.0.5790.170",
        "114": "114.0.5735.90",
        "113": "113.0.5672.63",
        "112": "112.0.5615.49",
        "111": "111.0.5563.64",
        "110": "110.0.5481.77",
        "109": "109.0.5414.74",
    }
    
    # Look up the exact Chromedriver version for this Chrome version
    if version in version_map:
        driver_version = version_map[version]
    else:
        # If Chrome version not found (newer than our list), use latest available
        print(f"Chrome version {version} not found in mapping, using latest chromedriver")
        driver_version = "120.0.6099.109"  # Default to latest
    
    # ===========================================================================
    # STEP 3: CONSTRUCT DOWNLOAD URL AND SETUP PATHS
    # ===========================================================================
    # Build the full download URL for the Chromedriver archive
    download_url = f"https://chromedriver.storage.googleapis.com/{driver_version}/chromedriver_{platform_name}.zip"
    
    # Create a temporary directory for downloading and extracting
    temp_dir = tempfile.mkdtemp()
    zip_path = os.path.join(temp_dir, "chromedriver.zip")
    
    try:
        # ===========================================================================
        # STEP 4: DOWNLOAD CHROMEDRIVER ARCHIVE
        # ===========================================================================
        print(f"Downloading chromedriver version {driver_version} from {download_url}")
        # Download the ZIP file from Google's servers
        urlretrieve(download_url, zip_path)
        
        # ===========================================================================
        # STEP 5: EXTRACT CHROMEDRIVER FROM ZIP
        # ===========================================================================
        # Extract all files from the ZIP archive
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(temp_dir)
        
        # ===========================================================================
        # STEP 6: LOCATE EXTRACTED CHROMEDRIVER
        # ===========================================================================
        # The executable name differs by platform
        if system == "Windows":
            chromedriver_path = os.path.join(temp_dir, "chromedriver.exe")
        else:
            chromedriver_path = os.path.join(temp_dir, "chromedriver")
            # Make the file executable on Unix systems
            # 0o755 = rwxr-xr-x (owner can execute, others can read/execute)
            os.chmod(chromedriver_path, 0o755)
        
        # ===========================================================================
        # STEP 7: CREATE INSTALLATION DIRECTORY
        # ===========================================================================
        # Determine where to install Chromedriver (platform-specific)
        if system == "Windows":
            # On Windows, use LocalAppData folder (doesn't need admin)
            install_dir = os.path.join(os.environ.get('LOCALAPPDATA', os.path.expanduser("~")), "ChromeDriver")
        else:
            # On Unix, use hidden folder in home directory
            install_dir = os.path.join(os.path.expanduser("~"), ".chromedriver")
        
        # Create the directory if it doesn't exist
        os.makedirs(install_dir, exist_ok=True)
        
        # ===========================================================================
        # STEP 8: INSTALL CHROMEDRIVER
        # ===========================================================================
        # Copy Chromedriver to the installation directory
        install_path = os.path.join(install_dir, os.path.basename(chromedriver_path))
        shutil.copy2(chromedriver_path, install_path)  # copy2 preserves metadata
        
        print(f"Installed chromedriver to {install_path}")
        return install_path
    
    except Exception as e:
        print(f"Error downloading/installing chromedriver: {str(e)}")
        return None
    finally:
        # ===========================================================================
        # STEP 9: CLEANUP TEMPORARY FILES
        # ===========================================================================
        # Always clean up the temporary directory (even if installation failed)
        shutil.rmtree(temp_dir, ignore_errors=True)

def main():
    """
    Main orchestration function for Chromedriver setup.
    
    WORKFLOW:
    1. Print "Setting up chromedriver..."
    2. Call get_chrome_version() to detect installed Chrome version
    3. If detection fails, exit with error
    4. Print detected version to inform user
    5. Call download_chromedriver() to download and install matching version
    6. If installation fails, exit with error
    7. Add Chromedriver to PATH environment variable
    8. Test Chromedriver by running it with --version flag
    9. Print success message with Chromedriver location
    
    SUCCESS INDICATORS:
    - Chromedriver binary is executable and in PATH
    - Running "chromedriver --version" succeeds
    - Version output matches expected format
    
    ERROR SCENARIOS:
    - Chrome not detected -> Exit code 1
    - Chromedriver download fails -> Exit code 1
    - Chromedriver test fails -> Exit code 1
    
    RETURNS:
        None (exits with code 0 on success, 1 on failure)
    """
    print("Setting up chromedriver...")
    
    # STEP 1: DETECT CHROME VERSION
    # Get the version of Chrome installed on this system
    chrome_version = get_chrome_version()
    if not chrome_version:
        print("Could not detect Chrome version. Please install Chrome or Chromium.")
        sys.exit(1)
    
    # Inform user of detected version
    print(f"Detected Chrome version: {chrome_version}")
    
    # STEP 2: DOWNLOAD AND INSTALL MATCHING CHROMEDRIVER
    # Download the Chromedriver version that matches the detected Chrome
    chromedriver_path = download_chromedriver(chrome_version)
    if not chromedriver_path:
        print("Failed to install chromedriver.")
        sys.exit(1)
    
    # STEP 3: ADD TO PATH
    # Add the Chromedriver installation directory to PATH
    # This allows the Python Selenium library to find Chromedriver automatically
    os.environ["PATH"] = os.path.dirname(chromedriver_path) + os.pathsep + os.environ["PATH"]
    
    # STEP 4: TEST CHROMEDRIVER
    # Verify that Chromedriver is working by running it with --version
    try:
        version_output = subprocess.check_output([chromedriver_path, "--version"], stderr=subprocess.STDOUT)
        print(f"Chromedriver version: {version_output.decode('utf-8').strip()}")
        print("Chromedriver setup completed successfully!")
    except Exception as e:
        print(f"Error testing chromedriver: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main() 