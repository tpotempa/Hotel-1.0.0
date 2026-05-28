import hashlib
import random

def _generate_initial_hash():
    return hashlib.sha256(str(random.random()).encode('utf-8')).hexdigest()

def _apply_hash(hash_value, iterations):
    for _ in range(iterations):
        hash_value = hashlib.sha256(hash_value.encode('utf-8')).hexdigest()
    #print(f"Hash value is {hash_value}.")
    return hash_value

class HotelSystem:
    def __init__(self):
        self.rooms = {}
        self.readers = {}

    def initialize_system(self, room_ids):
        for room_id in room_ids:
            initial_hash = _generate_initial_hash()
            self.rooms[room_id] = {
                'current_hash': initial_hash,
                'current_iteration': 10
            }
            end_hash = _apply_hash(initial_hash, 10)
            self.readers[room_id] = end_hash
            print(f"Initialization card reader for room {room_id} with end hash {end_hash} of hashchain.")

    def program_card(self, room_id, guest_number):
        room_info = self.rooms[room_id]
        iterations_left = room_info['current_iteration'] - guest_number
        return _apply_hash(room_info['current_hash'], iterations_left)

    def open_room(self, room_id, card_hash):
        reader_hash = self.readers[room_id]

        if reader_hash == card_hash:
            print(f"Room {room_id} opened successfully!")
            return True

        calculated_hash = _apply_hash(card_hash, 1)
        if reader_hash == calculated_hash:
            self.readers[room_id] = card_hash
            print(f"Room {room_id} opened successfully and reader hash updated.")
            return True

        print(f"Access denied to Room {room_id}.")
        return False


# Tworzenie i inicjalizacja systemu
hotel = HotelSystem()
hotel.initialize_system([101, 102, 103, 104, 105])


# Programowanie krty dostępu nr 1 dla gościa
guest_card_1 = hotel.program_card(101, 1)

# Otwarcie pokoju 101 uprawnioną kartą dostępu nr 1
hotel.open_room(101, guest_card_1)

# Kolejne otwarcie pokoju 101 uprawnioną kartą dostępu nr 1
hotel.open_room(101, guest_card_1)


# Programowanie krty dostępu nr 2 dla gościa
guest_card_2 = hotel.program_card(101, 2)

# Otwarcie pokoju 101 uprawnioną kartą dostępu nr 2
hotel.open_room(101, guest_card_2)

# Nieudane otwarcie pokoju 101 nieuprawnioną kartą dostępu nr 1
hotel.open_room(101, guest_card_1)