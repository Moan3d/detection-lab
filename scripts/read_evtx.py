#!/usr/bin/env python
import Evtx.Evtx as evtx
import Evtx.Views as e_views
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("-e", "--event", type=str, help="Path to Windows Evtx event log file")
args = parser.parse_args()

with evtx.Evtx(args.event) as log:
    print(e_views.XML_HEADER)
    print("<Events>")
    for record in log.records():
        print(record.xml())
    print("<Events>")

