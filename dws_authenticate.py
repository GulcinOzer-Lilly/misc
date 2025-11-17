#!/usr/bin/env python
# -*- coding: utf-8 -*-
#################################################################################
# FILENAME   : dws_authenticate.py
# AUTHOR     : Gulcin Ozer <ozer_gulcin@lilly.com> with help of Claude :)
# DATE       : 2025-11-17
# PROJECT    : DWS API Authentication
# DESCRIPTION: Simple script to authenticate with DWS API each morning
#              Run this before your workflows to establish session
#################################################################################

import dws_impl  # type: ignore
from dws_impl.research_data_compound_v1_0 import research_data_compound_v1_0  # type: ignore

#################################################################################

def authenticate():
    """Trigger DWS API authentication."""
    
    rdc = research_data_compound_v1_0()
    rdc.get_sirna_base64_images(lsn="4095614")
    
    print("✓ Authentication successful!")
    print("✓ Session established")

#################################################################################

if __name__ == "__main__":
    authenticate()

## END OF FILE
