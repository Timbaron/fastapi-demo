from models.index import Item

class ItemService: 
    def __init__(self):
        self.item = []

    def create_item(self, item_data):
        data = {
            "id": len(self.item) + 1,   # auto-increment ID
            **item_data.dict()          # unpack item_data fields
        }
        self.item.append(data)
        return self

    def get_items(self):
        return self.item
    
    def get_item(self, item_id: int): 
        for item in self.item:
            if item["id"] == item_id:
                return item
            return None
        
    def update_item(self, item_id: int, item_data: Item): 
        for index, item in enumerate(self.item): #enumerate: it numbers and assigns index to each item in the list
            if item["id"] == item_id:
                updated_item = {
                    "id": item_id,
                    **item_data.dict()
                }
                self.item[index] = updated_item
                return updated_item
        return None
    
    def delete_item(self, item_id: int):
        for index, item in enumerate(self.item):
            if item["id"] == item_id:
                deleted_item = self.item.pop(index)
                return deleted_item
        return None
