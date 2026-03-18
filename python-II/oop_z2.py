import yaml
import os


class CarPool:
    def __init__(self, branch_name):
        # Iniciraj CarPool with a branch name & create YAML database
        self.branch_name = branch_name
        self.db_file = f"{branch_name}.yaml"
        # Iniciraj bazu ako ne postoji
        if not os.path.exists(self.db_file):
            with open(self.db_file, 'w') as f:
                yaml.dump({}, f)

    def _load_db(self):
        """Load database from YAML file."""
        with open(self.db_file, 'r') as f:
            data = yaml.safe_load(f)
            return data if data else {}

    def _save_db(self, data):
        """Save database to YAML file."""
        with open(self.db_file, 'w') as f:
            yaml.dump(data, f, default_flow_style=False)

    def _find_car_by_identifier(self, db, vin=None, plate=None):
        """Find a car VIN by searching with VIN or plate."""
        if vin:
            return vin if vin in db else None
        elif plate:
            for car_vin, car_data in db.items():
                if car_data.get('plate') == plate:
                    return car_vin
        return None

    def add_car(self, vendor, model, vin, year, fuel_type, doors, body_type,
                mileage, plate, is_active):
        """Add a new car to the car pool."""
        db = self._load_db()

        car_data = {
            'vendor': vendor,
            'model': model,
            'vin': vin,
            'year': year,
            'fuel_type': fuel_type,
            'doors': doors,
            'body_type': body_type,
            'mileage': mileage,
            'plate': plate,
            'is_active': is_active,
            'is_rented': False,
            'pick_up_date_time': None,
            'drop_off_date_time': None,
            'renter_name': None
        }

        db[vin] = car_data
        self._save_db(db)
        print(f"INFO: Car {vin} has been added to the Car Pool")

    def rent_car(self, pick_up_date_time, drop_off_date_time, renter_name, vin=None, plate=None):  # noqa: E501
        """Rent a car from the pool."""
        if not vin and not plate:
            print("CRITICAL: Method rent_car requires either 'vin' or 'plate'")
            return

        db = self._load_db()
        car_vin = self._find_car_by_identifier(db, vin, plate)

        if not car_vin or not db[car_vin]['is_active'] or db[car_vin]['is_rented']:  # noqa: E501
            vin_to_display = vin if vin else car_vin if car_vin else "UNKNOWN"
            print(f"CRITICAL: Not able to rent a car {vin_to_display}, it is either inactive, or already rented or VIN has not been found in our records!")  # noqa: E501
            return

        db[car_vin]['is_rented'] = True
        db[car_vin]['pick_up_date_time'] = pick_up_date_time
        db[car_vin]['drop_off_date_time'] = drop_off_date_time
        db[car_vin]['renter_name'] = renter_name

        self._save_db(db)
        print(f"SUCCESS: Car {car_vin} has been rented!")

    def return_car(self, vin=None, plate=None):
        """Return a rented car."""
        db = self._load_db()
        car_vin = self._find_car_by_identifier(db, vin, plate)

        if car_vin:
            db[car_vin]['is_rented'] = False
            db[car_vin]['pick_up_date_time'] = None
            db[car_vin]['drop_off_date_time'] = None
            db[car_vin]['renter_name'] = None

            self._save_db(db)
            print(f"SUCCESS: Car {car_vin} has been returned!")

    def remove_car(self, vin):
        """Remove a car from the pool."""
        db = self._load_db()

        if vin in db:
            if db[vin]['is_rented']:
                print(f"CRITICAL: Cannot remove car {vin}, it is currently rented!")  # noqa: E501
                return

            del db[vin]
            self._save_db(db)
            print(f"WARNING: Car {vin} has been removed from Car Pool")

    def delete_branch(self):
        """Delete the entire branch database."""
        if os.path.exists(self.db_file):
            os.remove(self.db_file)


if __name__ == '__main__':
    # Kreiraj novu poslovnicu
    zagreb = CarPool("zagreb")
    # dodaj novo vozilo u Car Pool
    new_car = {
        "vendor": "Hyundai",
        "model": "Santa Fe Sport",
        "vin": "5XYZT3LB8EG143356",
        "year": 2014,
        "fuel_type": "Petrol",
        "doors": 4,
        "body_type": "Truck",
        "mileage": 96000,
        "plate": "ZG7328TP",
        "is_active": True
    }
    zagreb.add_car(**new_car)
    new_car = {
        "vendor": "Toyota",
        "model": "Sienna",
        "vin": "5TDYK3DC3FS584080",
        "year": 2014,
        "fuel_type": "Diesel",
        "doors": 4,
        "body_type": "Minivan",
        "mileage": 32780,
        "plate": "ZG1943MF",
        "is_active": True,
    }
    zagreb.add_car(**new_car)
    new_car = {
        "vendor": "Dodge",
        "model": "Challenger",
        "vin": "2C3CDYBT9DH639796",
        "year": 2016,
        "fuel_type": "Petrol",
        "doors": 2,
        "body_type": "Coupe",
        "mileage": 12450,
        "plate": "ZG8522AF",
        "is_active": True,
    }
    zagreb.add_car(**new_car)
    new_car = {
        "vendor": "Toyota",
        "model": "RAV4",
        "vin": "2T1KU4EE1DC091509",
        "year": 2013,
        "fuel_type": "Petrol",
        "doors": 4,
        "body_type": "SUV",
        "mileage": 230017,
        "plate": "ZG4408FI",
        "is_active": False,
    }
    zagreb.add_car(**new_car)


# Rent some car
# Case1: we forgot to provide neither vin, nor plate
zagreb.rent_car("2023-10-10 17:00:00", "2023-10-15 23:00:00", "Marko Markovic")  # noqa: E501

# Case2: rent, select by plate
zagreb.rent_car("2023-10-10 17:00:00", "2023-10-15 23:00:00", "Marko Markovic", plate="ZG8522AF")  # noqa: E501

# Case3: rent, select by vin
zagreb.rent_car("2023-10-11 09:00:00", "2023-10-16 22:00:00", "Ivan Ivanovic", vin="5XYZT3LB8EG143356")  # noqa: E501

# Case4: try to re-rent the car that has already been rented
zagreb.rent_car("2023-10-11 09:00:00", "2023-10-16 22:00:00", "Ivan Ivanovic", vin="5XYZT3LB8EG143356")  # noqa: E501

# Return cars
zagreb.return_car(plate="ZG8522AF")
zagreb.return_car(vin="5XYZT3LB8EG143356")
# Remove car from pool
zagreb.remove_car("5XYZT3LB8EG143356")

# Delete branch
# zagreb.delete_branch()
