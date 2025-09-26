#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/get_input_args.py
#                                                                             
# PROGRAMMER: Rashmi Sharma
# DATE CREATED: 26/09/25                                  
# REVISED DATE: 
# PURPOSE: Retrieves 3 command line inputs from user using argparse.
#          If user doesn’t provide inputs, defaults are used:
#            1. --dir with default value 'pet_images/'
#            2. --arch with default value 'vgg'
#            3. --dogfile with default value 'dognames.txt'
#
##
import argparse

def get_input_args():
    """
    Retrieves and parses 3 command line arguments from user:
      1. --dir : path to folder of images
      2. --arch : CNN model architecture
      3. --dogfile : text file with dog names
    Returns:
      parse_args() - data structure storing command line arguments
    """
    # Create ArgumentParser object
    parser = argparse.ArgumentParser()

    # Argument 1: --dir with default value 'pet_images/'
    parser.add_argument('--dir', type=str, default='pet_images/',
                        help='Path to folder of images')

    # Argument 2: --arch with default value 'vgg'
    parser.add_argument('--arch', type=str, default='vgg',
                        help='CNN model architecture (resnet, alexnet, vgg)')

    # Argument 3: --dogfile with default value 'dognames.txt'
    parser.add_argument('--dogfile', type=str, default='dognames.txt',
                        help='Text file containing dog names')

    # Parse and return arguments
    return parser.parse_args()
