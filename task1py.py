class User:
    def __init__(self, primary_key=False, nullable= True,default=None):
        self.primary_key = primary_key
        self.nullable = nullable
        self.default = default
class Integer(User):
    pass
class String(User):
    class String():
        def __init__(self, length=255, **kwargs):
            super().__init__(**kwargs)
            self.length = length
            #.....
class UserMeta(type):
    def __new__(cls, name, bases, attrs):
        fields = {}
        for key, value in attrs.items():
            if isinstance(value, User):
                fields[key] = value
        attrs['_fields'] = fields
        attrs['_data'] = []
        attrs['_id_counter'] = 1
        return super().__new__(cls, name, bases, attrs)

    """

    class UserModel(metaclass=UserMeta):
        @classmethod
        def create(cls, **kwargs):
            record = kwargs.copy()
            record['id'] = cls._id_counter
            cls._id_counter += 1
            cls._data.append(record)
            return record

        @classmethod
        def get(cls, id):
            for record in cls._data:
                if record['id'] == id:
                    return record
            return None

        @classmethod
        def update(cls, id, **kwargs):
            for record in cls._data:
                if record['id'] == id:
                    record.update(kwargs)
                    return record
            return None

        @classmethod
        def delete(cls, id):
            cls._data = [r for r in cls._data if r['id'] != id]

        @classmethod
        def filter(cls, **kwargs):
            results = []
            for record in cls._data:
                if all(record.get(k) == v for k, v in kwargs.items()):
                    results.append(record)
            return results
            
    """


""" class MyUser(UserModel):
  id = Integer(primary_key=True)
  name = String()
  email = String()
"""
"""
MyUser.create(name="Ruba", email="ruba@example.com")
MyUser.create(name="Lina", email="lina@example.com")

print(MyUser.get(1))
MyUser.update(1, name="Ruba Updated")
print(MyUser.filter(name="Ruba Updated"))
MyUser.delete(2)
print(MyUser._data)
"""