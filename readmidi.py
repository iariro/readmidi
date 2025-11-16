import glob
import sys
from SMF import SMF

if __name__ == '__main__':
    for file_name in glob.glob(sys.argv[1]):
        print(file_name)
        smf = SMF(file_name)
        track_list = smf.read_all_track()
        if track_list is None:
            continue
        offset = 14
        for track in track_list:
            chunk_length = track.chunk_length
            print(f"\t{track.track_no} {track.chunk_type} {chunk_length} offset={offset:x}")
            if len([event for event in track.event_list if event.event_type in ['NoteOn', 'NoteOff']]) > 0:
                for event in track.event_list:
                    if event.event_type in ('NoteOn', 'NoteOff', 'Pitch', 'CC'):
                        continue
                    if event.event_type == 'Meta' and event.value == 'terminate':
                        continue
                    print(f"\t{event.delta:5} {event.event_type:5} {event.value}")
            offset += 4 + 4 + chunk_length
