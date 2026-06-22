def greedy_discharge(energy, packets):
    # sort packets from largest to smallest
    packets.sort(reverse=True)
    
    used_packets = []
    
    # check each packet size
    for packet in packets:
        # as long as the remaining energy is greater than or equal to the packet, use that packet
        while energy >= packet:
            used_packets.append(packet)
            energy -= packet  # subtract the packet value from the energy
            
    # if packet sizes didn't perfectly match the target energy
    if energy > 0:
        return []
        
    return used_packets
