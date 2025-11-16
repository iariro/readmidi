import re
from ByteArray import ByteArray

def dump_sys_ex(sys_ex: ByteArray):
    if re.match('41 10 42 12 00 00 7f', sys_ex.dump2(0, 7)):
        return f'System Mode Set={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 00 04', sys_ex.dump2(0, 7)):
        return f'Master Volume={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 00 7f', sys_ex.dump2(0, 7)):
        return f'Mode Set={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 01 30', sys_ex.dump2(0, 7)):
        return f'Reverb Macro={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 01 33', sys_ex.dump2(0, 7)):
        return f'Reverb Level={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 01 34', sys_ex.dump2(0, 7)):
        return f'Reverb Time={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 01 3a', sys_ex.dump2(0, 7)):
        return f'Chorus Level={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 02 00', sys_ex.dump2(0, 7)):
        return f'EQ Low Freq={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 02 01', sys_ex.dump2(0, 7)):
        return f'EQ Low Gain={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 02 02', sys_ex.dump2(0, 7)):
        return f'EQ High Freq={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 02 03', sys_ex.dump2(0, 7)):
        return f'EQ High Gain={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 03 00', sys_ex.dump2(0, 7)):
        return f'EFX TYPE={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 03', sys_ex.dump2(0, 7)):
        return f'EFX Param{sys_ex.data[6] - 2}={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 03 1b', sys_ex.dump2(0, 7)):
        return f'EFX Control Src1={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 03 1c', sys_ex.dump2(0, 7)):
        return f'EFX Control Depth1={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 03 1f', sys_ex.dump2(0, 7)):
        return f'EFX Send EQ Switch={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 1. 3[0-7]', sys_ex.dump2(0, 7)):
        return f'Tone Modify={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 4. 20', sys_ex.dump2(0, 7)):
        return f'EQ ON/OFF?={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 4. 22', sys_ex.dump2(0, 7)):
        return f'Part EFX Assign={sys_ex.data[7]}'
    elif re.match('41 42 12 40 4. 20', sys_ex.dump2(0, 7)):
        return f'EQ ON/OFF={sys_ex.data[7]}'
    elif re.match('41 10 42 12 40 42 22', sys_ex.dump2(0, 7)):
        return f'PART EFX ASSIGN={sys_ex.data[7]}'
    elif re.match('41 10 45', sys_ex.dump2(0, 3)):
        return f'LCD Text="{sys_ex.substring(7, len(sys_ex.data) - 2).to_string()}"'
    elif re.match('7e 7f 09 01 f7', sys_ex.dump2(0, 5)):
        return f'GS Reset'
    elif re.match('f0 7e 7f 09 01 f7', sys_ex.dump2(0, 6)):
        return f'GM System On'
    else:
        return None
