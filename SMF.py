from control_change_list import control_change_list
import note_list
from typing import Generator
from ByteArray import ByteArray
from sys_ex import dump_sys_ex

class Event:
    def __init__(self, delta: int, event_type: str, value: str):
        self.delta: int = delta
        self.event_type: str = event_type
        self.value: str = value

class Track:
    def __init__(self, track_no: int, chunk_type: str, chunk_length: int):
        self.track_no: int = track_no
        self.chunk_type: str = chunk_type
        self.chunk_length: int = chunk_length
        self.event_list: list[Event] = []

class SMF:
    def __init__(self, file_name: str|None = None):
        if file_name is None:
            return
        with open(file_name, mode='rb') as file:
            self.data: bytes = file.read()
        self.offset: int = 0

    def read(self, length_list: list[int]) -> Generator[ByteArray]:
        for length in length_list:
            yield ByteArray(self.data[self.offset:self.offset + length])
            self.offset += length

    def read_delta(self) -> int:
        delta: int = 0
        for j in range(4):
            n: int = self.data[self.offset]
            self.offset += 1
            delta <<= 7
            if n < 0x80:
                delta += n
                break
            else:
                delta += n & 0x7f
        return delta

    def read_all_track(self) -> list[Track]|None:
        chunk_type_b, length_b, format_b, track_count_b, time_unit_b = self.read([4, 4, 2, 2, 2])

        if chunk_type_b.to_string() != 'MThd':
            return None

        track_count: int = track_count_b.to_int()

        print(f'chunk_type={chunk_type_b.to_string()} format={format_b.to_int()} track_count={track_count_b.to_int()} time_unit={time_unit_b.dump()}')

        track_list: list[Track] = []
        for i in range(track_count):
            chunk_type_b, length_b = self.read([4, 4])
            chunk_length: int = length_b.to_int()

            track: Track = Track(i, chunk_type_b.to_string(), chunk_length)
            track_list.append(track)

            chunk_offset: int = self.offset
            b1: ByteArray
            b1_prev: ByteArray
            while self.offset < chunk_offset + chunk_length:
                delta: int = self.read_delta()
                (b1,) = self.read([1])
                b2 = None
                if b1.to_int() < 0x80:
                    # ランニングステータス
                    b2 = b1
                    b1 = b1_prev

                if b2 is None:
                    # ランニングステータス以外
                    (b2,) = self.read([1])

                event: Event
                if 0x80 <= b1.to_int() <= 0x8f:
                    # ノートオフ
                    (vv,) = self.read([1])
                    event = Event(delta, 'NoteOff', f'{b2.dump()} {vv.dump()}')
                elif 0x90 <= b1.to_int() <= 0x9f:
                    # ノートオン
                    (vv,) = self.read([1])
                    event = Event(delta, 'NoteOn', f'{b2.dump()} {vv.dump()}')
                elif 0xa0 <= b1.to_int() <= 0xaf:
                    # ポリフォニックキープレッシャー
                    (vv,) = self.read([1])
                    event = Event(delta, 'PKPress', f'{b2.to_int():<2}:{control_change_list[b2.to_int()]} {vv.dump()}')
                elif 0xb0 <= b1.to_int() <= 0xbf:
                    # コントロールチェンジ
                    (vv,) = self.read([1])
                    event = Event(delta, 'CC', f'{b2.to_int():<2}:{control_change_list[b2.to_int()]} {vv.dump()}')
                elif 0xc0 <= b1.to_int() <= 0xcf:
                    # プログラムチェンジ
                    event = Event(delta, 'PC', f'{note_list.note_list[b2.to_int()]}')
                elif 0xd0 <= b1.to_int() <= 0xdf:
                    # チャンネルプレッシャー
                    event = Event(delta, 'Press', f'{b2.dump()}')
                elif 0xe0 <= b1.to_int() <= 0xef:
                    # ピッチベンド
                    (ll,) = self.read([1])
                    event = Event(delta, 'Pitch', f'{b2.dump()} {ll.dump()}')
                elif b1.to_int() == 0xf0:
                    # システムエクスクルーシブメッセージ
                    length: int = b2.to_int()
                    if length > 0:
                        (sys_ex,) = self.read([length])
                        event = Event(delta, 'SysEx', f'{b1.dump()} {b2.dump()}  {sys_ex.dump()} - {dump_sys_ex(sys_ex)}')
                    else:
                        event = Event(delta, 'SysEx', f'{b1.dump()} {b2.dump()}')
                elif b1.to_int() == 0xff:
                    # メタイベント
                    length = self.read_delta()
                    (meta_data,) = self.read([length])
                    if b2.to_int() == 0x01:
                        event = Event(delta, 'Meta', f'text="{meta_data.to_string().replace("\n", "")}"')
                    elif b2.to_int() == 0x02:
                        event = Event(delta, 'Meta', f'auth="{meta_data.to_string()}"')
                    elif b2.to_int() == 0x03:
                        event = Event(delta, 'Meta', f'title="{meta_data.to_string()}"')
                    elif b2.to_int() == 0x04:
                        event = Event(delta, 'Meta', f'inst="{meta_data.to_string()}"')
                    elif b2.to_int() == 0x05:
                        event = Event(delta, 'Meta', f'lyric="{meta_data.to_string()}"')
                    elif b2.to_int() == 0x06:
                        event = Event(delta, 'Meta', f'marker="{meta_data.dump()}"')
                    elif b2.to_int() == 0x20:
                        event = Event(delta, 'Meta', f'ChPrefix="{meta_data.to_string()}"')
                    elif b2.to_int() == 0x2f:
                        event = Event(delta, 'Meta', 'terminate')
                    elif b2.to_int() == 0x51:
                        event = Event(delta, 'Meta', f'tempo={meta_data.dump()}')
                    elif b2.to_int() == 0x54:
                        event = Event(delta, 'Meta', f'SMTPEOffset={meta_data.dump()}')
                    elif b2.to_int() == 0x58:
                        event = Event(delta, 'Meta', f'time={meta_data.dump()}')
                    elif b2.to_int() == 0x59:
                        event = Event(delta, 'Meta', f'key={meta_data.dump()}')
                    elif b2.to_int() == 0x7f:
                        event = Event(delta, 'Meta', f'seq={meta_data.dump()}')
                    else:
                        print(f'\tmeta?{b2.dump()}')
                else:
                    print(f'\ttop?{b1.dump()}')
                track.event_list.append(event)
                b1_prev = b1

        return track_list
