#!/bin/bash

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