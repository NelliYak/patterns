class Config:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.data = {}
        return cls._instance
    
    def set(self, key, value):
        self.data[key] = value
    
    def get(self, key):
        return self.data.get(key)

# Пример использования
if __name__ == "__main__":
    config1 = Config()
    config2 = Config()
    config1.set("язык", "русский")
    print(f"Config2 язык: {config2.get('язык')}")
    print(f"Это один объект: {config1 is config2}")
