#!/bin/bash

source .venv/bin/activate

tmux new-session -d -s BootAiAgent

tmux rename-window -t BootAiAgent:0 'nvim'

tmux send-keys -t BootAiAgent:1 'nvim' C-m

tmux new-window -t BootAiAgent:2 

tmux new-window -t BootAiAgent:3

tmux attach -t BootAiAgent



