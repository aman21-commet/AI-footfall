import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from database.save_event import save_footfall_event

person_positions = {}
counted_ids = set()
footfall_count = 0


def process_track(track_id, center_x, center_y, footfall_line):

    global footfall_count

    line_y = (
        footfall_line[0][1] +
        footfall_line[1][1]
    ) // 2

    if track_id in person_positions:

        prev_x, prev_y = person_positions[track_id]

        crossed = (
            prev_y < line_y and
            center_y >= line_y
        )

        if crossed and track_id not in counted_ids:

            counted_ids.add(track_id)

            footfall_count += 1

            save_footfall_event(track_id)

            print(f"FOOTFALL -> {track_id}")

    person_positions[track_id] = (
        center_x,
        center_y
    )

    return footfall_count