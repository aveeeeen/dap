FROM debian:bookworm-slim
ARG VNC_PASSWORD

# 環境変数の設定（非対話モード、パイプエラーの回避）
ENV DEBIAN_FRONTEND=noninteractive

# 必要なパッケージのインストール
# 1. MPD (Backend)
# 2. Python & pip
# 3. Qt6の動作に必要な最小限のGUIライブラリ (X11/GL)
RUN apt update && apt install -y --no-install-recommends \
    sudo \
    pulseaudio \
    paprefs \
    pavucontrol \
    mpd \
    mpc \
    python3 \
    python3-pip \
    python3-venv \
    libgl1-mesa-glx \
    libgl1-mesa-dev \
    libglib2.0-0 \
    libxext6 \
    libx11-6 \
    libxkbcommon-x11-0 \
    libxcb-cursor0 \
    libxcb-icccm4 \
    libxcb-keysyms1 \
    libxcb-shape0 \
    libxcb-xfixes0 \
    libxcb-render-util0 \
    libxcb-xinerama0 \
    libxcb-randr0 \
    libdbus-1-3 \
    lxde \
    tigervnc-standalone-server \
    tigervnc-common \
    tigervnc-tools \
    novnc \ 
    websockify \
    && apt clean && rm -rf /var/lib/apt/lists/*

WORKDIR /usr/app

# 実行権限などの調整
CMD ["/bin/bash"]