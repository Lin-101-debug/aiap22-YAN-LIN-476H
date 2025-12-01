#!/bin/bash
 
echo "Running Logistic Regression..."
python3 src/train.py --model lr
 
echo "Running Random Forest..."
python3 src/train.py --model rf
 
echo "Running Gradient Boost..."
python3 src/train.py --model gb