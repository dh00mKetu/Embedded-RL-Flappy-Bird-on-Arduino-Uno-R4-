import numpy as np
q_table=np.load("q_table.npy")
#for i in q_table:
pref_action_state_array=(np.argmax(q_table,axis=3))
pref_action_state_array_8bit=pref_action_state_array.astype(np.uint8)
flat_pref_action_state_array_8bit=pref_action_state_array_8bit.flatten(order="C")
packed_flat_pref_action_state_array_8bit=np.packbits(flat_pref_action_state_array_8bit,bitorder="big")
unpacked_flat_pref_action_state_array_8bit=np.unpackbits(packed_flat_pref_action_state_array_8bit,bitorder='big')
arr=np.array_equal(unpacked_flat_pref_action_state_array_8bit,flat_pref_action_state_array_8bit)
packing_order=8
def get_packed_action(bird_row,hole_tag,wall_distance):#retrieving the action from the array we are gonna export to the arduino
    flat_index=(36*bird_row)+(6*hole_tag)+(wall_distance-1)
    
    byte_index=flat_index//packing_order
    
    bit_offset=(flat_index%packing_order)

    shift_amount=7-bit_offset


    byte=(packed_flat_pref_action_state_array_8bit[byte_index])

    shifted_byte=(byte>>shift_amount)
    
    expected_action=shifted_byte&1
    return(expected_action)

#checking for mismatches b/w our compressed policy and the OG data(q_table)
mismatches=0
for a in range(8):
    for b in range(6):
        for c in range(1,7):
            packed_action=get_packed_action(a,b,c)
            original_action=np.argmax(q_table[a,b,(c-1)])
            if (packed_action!=original_action):
                mismatches+=1


if (mismatches!=0):
    raise RuntimeError("Policy Mismatched!!")
else:

    string_packed_flat_pref_action_state_array_8bit=[str(item) for item in packed_flat_pref_action_state_array_8bit]
    joined_string_packed_flat_pref_action_state_array_8bit=", ".join(string_packed_flat_pref_action_state_array_8bit)

    with open("policy.h","w") as file:
        file.write("#pragma once\n")
        file.write("#include <stdint.h>\n")
        file.write(f"const uint8_t policy[36] = {{{joined_string_packed_flat_pref_action_state_array_8bit}}};")


string_actions=[str(item) for item in flat_pref_action_state_array_8bit]
join_actions="\n".join(string_actions)

with open("reference_actions.txt","w") as file:
    file.write(join_actions + "\n")
        