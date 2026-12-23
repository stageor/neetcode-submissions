class Solution(object):
    def carFleet(self, target, position, speed):
        # pair each car's position with its speed, closest to the target first
        cars = []
        for car_number in range(len(position)):
            cars.append((position[car_number], speed[car_number]))
        cars.sort(reverse=True)

        fleet_count = 0
        time_of_fleet_ahead = 0.0     # arrival time of the nearest fleet in front

        for car_position, car_speed in cars:
            time_to_target = float(target - car_position) / car_speed

            # slower to arrive than the fleet ahead -> it can never catch it -> new fleet
            starts_new_fleet = (time_to_target > time_of_fleet_ahead)
            if starts_new_fleet:
                fleet_count += 1
                time_of_fleet_ahead = time_to_target
            # otherwise it catches up and gets stuck behind that fleet

        return fleet_count