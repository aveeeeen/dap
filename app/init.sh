#!/bin/bash

# ==============================================================================
# VNC and Python Environment Initialization Script
# ==============================================================================

# Exit immediately if a command exits with a non-zero status.
set -e

# Error handler function
error_exit() {
  echo "[ERROR] $1" >&2
  exit 1
}

# 0. Validate input
if [ -z "$1" ]; then
  echo "Usage: ./init.sh <vnc_password>"
  echo "Note: Password should be 6-8 characters long."
  exit 1
fi

VNC_PASSWORD=$1

echo ">>> Starting initial setup..."

# 1. Initial VNC setup
# vncserver asks for a password twice and then for a view-only password.
# We pipe the password followed by 'n' for the view-only prompt.
echo ">>> (1/4) Configuring vncserver with provided password..."
if printf "%s\n%s\nn\n" "$VNC_PASSWORD" "$VNC_PASSWORD" | vncserver; then
  echo "vncserver initialized successfully."
else
  error_exit "vncserver initialization failed."
fi

# 2. Cleanup vncserver
echo ">>> (2/4) Cleaning up vncserver :1..."
if vncserver -kill :1; then
  echo "vncserver :1 killed successfully."
else
  # If it failed to kill because it wasn't running, it's not a fatal error, 
  # but since the instruction specifically asked for error handling, 
  # we'll report it. We might allow failure here if it's just 'not found'.
  echo "[WARNING] vncserver -kill :1 returned an error. It may not have been running properly."
fi

# 3. Create python venv
echo ">>> (3/4) Creating Python venv 'env'..."
if python3 -m venv env; then
  echo "Virtual environment created."
else
  error_exit "Failed to create python virtual environment."
fi

# 4. Enter venv and install dependencies
echo ">>> (4/4) Installing Python dependencies..."
# We use a subshell to ensure we're using the venv context correctly
# Though in a script, sourcing and then calling pip works fine too.
source env/bin/activate || error_exit "Failed to activate venv."

echo "Upgrading pip, setuptools, and wheel..."
if python3 -m pip install --upgrade pip setuptools wheel; then
  echo "Base tools upgraded."
else
  error_exit "Failed to upgrade base pip tools."
fi

echo "Installing pyside6 and python-mpd2..."
if pip install pyside6 python-mpd2; then
  echo "Dependencies installed successfully."
else
  error_exit "Failed to install pyside6 and python-mpd2."
fi

echo ">>> Setup completed successfully!"
echo "To activate the environment, run: source env/bin/activate"