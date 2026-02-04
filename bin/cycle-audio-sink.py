#!/usr/bin/env python3

# Cycles through audio sinks. For use with binding to a keyboard shortcut.
# dnf install python3-pulsectl

import pulsectl

def filter_sinks(sinks):
    return [s for s in sinks if 'alsa' in s.name]

with pulsectl.Pulse('cycle-audio-sink') as pulse:
    sinks = pulse.sink_list()
    sinks = filter_sinks(sinks)

    if len(sinks) == 0:
        print("No audio sinks found (after filtering)")
        exit(1)

    current_sink = pulse.sink_default_get()
    next_sink = current_sink
    
    for idx, sink in enumerate(sinks):
        is_current = sink.index == current_sink.index
        if is_current:
            next_sink = sinks[(idx + 1) % len(sinks)]
        print(f"sink {sink.index} {sink.name} {'*' if is_current else ''}")

    if len(sinks) == 1:
        print("Only one audio sink found")
        exit(0)

    pulse.sink_default_set(next_sink)
