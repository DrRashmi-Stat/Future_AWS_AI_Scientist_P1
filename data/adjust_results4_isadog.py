#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/adjust_results4_isadog.py
#                                                                             
# PROGRAMMER: Rashmi Sharma
# DATE CREATED: 26/09/25                                
# REVISED DATE: 
# PURPOSE: Adjusts results_dic to indicate whether labels are of-a-dog or not.
##

def adjust_results4_isadog(results_dic, dogfile):
    """
    Adjusts the results dictionary to determine if classifier correctly 
    classified images 'as a dog' or 'not a dog'.
    Parameters:
      results_dic - Dictionary with key=image filename, value=list:
                    index 0 = pet image label (string)
                    index 1 = classifier label (string)
                    index 2 = 1/0 (match between pet and classifier labels)
                    NEW - index 3 = 1/0 (pet label is-a-dog / not-a-dog)
                    NEW - index 4 = 1/0 (classifier label is-a-dog / not-a-dog)
      dogfile - Text file with all valid dog names (one per line, lowercase).
    Returns:
      None - results_dic is mutable, so no return needed
    """
    # --- 1. Create dictionary of valid dog names ---
    dognames_dic = dict()
    with open(dogfile, "r") as infile:
        for line in infile:
            name = line.strip()
            if name and name not in dognames_dic:
                dognames_dic[name] = 1

    # --- 2. Process results_dic and extend with is-a-dog flags ---
    for key, value in results_dic.items():
        pet_label = value[0]
        classifier_label = value[1]

        # Check pet label
        pet_is_dog = 1 if pet_label in dognames_dic else 0

        # Check classifier label (handle multiple comma-separated names)
        classifier_is_dog = 0
        for clf_name in classifier_label.split(","):
            if clf_name.strip() in dognames_dic:
                classifier_is_dog = 1
                break

        # Extend the results list with [pet_is_dog, classifier_is_dog]
        results_dic[key].extend([pet_is_dog, classifier_is_dog])
