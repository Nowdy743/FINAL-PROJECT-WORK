class Hotel:
    def __init__(self):
        # Room list (indexing requirement)
        self.rooms = [101, 102, 103, 104, 105]
        
        # Dictionary to track room status
        # room_number: status
        self.room_status = {room: "Available" for room in self.rooms}

    def check_availability(self, room_number):
        if self.room_status.get(room_number) == "Available":
            return f"Room {room_number} is available."
        else:
            return self.suggest_next_room(room_number)
        
    def suggest_next_room(self,room_number):
        index = self.rooms.index(room_number)
        for next_room in self.rooms[index + 1:]:
            if self.room_status[next_room] == "Available":
                return f"Room {room_number} is occupied .Try Room {next_room}."
            return "No rooms available."
        
    def check_in(self,room_number):
        if self.room_status(room_number) == "Available":
            self.room_status(room_number)=="Occupied"
            return f"Checked into room{room_number}"
        return "Room occupied"
    
    def check_out(self,room_number):
        if self.room_status(room_number) == "Available":
            self.room_status(room_number)=="Occupied"
            return f"checked out of room {room_number}"
        
    