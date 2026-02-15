from faker import Faker
import uuid

faker = Faker()

class Transaction:
    def __init__(self):
        data = self._generate_data()

        self.id = data['id']
        self.send_account = data['name']
        self.receive_account = data['bank_number']
        self.transaction_time = data['address']
        self.volume = data['phone_number']

    def _generate_data(self):
        return {
            'id': uuid.uuid4().int,
            'name': faker.name(),
            'bank_number': uuid.uuid4().int,
            'phone_number': faker.phone_number(),
            'address': faker.address()
        }


if __name__ == "__main__":
    user = User()
    print(user.id)
