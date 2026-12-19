# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = username 
        PASS = password 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # Create a method to return the next available record number for use in the create method
            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        try:
            if data is not None: 
                result = self.database.animals.insert_one(data)  # data should be dictionary
                return result.acknowledged
            else: 
                return False
        except Exception as e:
            print("Error creating the document:", e)
            return False

    # Create method to implement the R in CRUD.
    def read(self, query):
        try:
            if query is not None:
                return list(self.database.animals.find(query))
            else:
                return []
        except Exception as e:
            print("Error reading documents:", e)
            return []
        
    # Create method to implement the U in CRUD.
    def update(self, query, data):
        try:
            if query and data is not None:
                # Update the matching record without replacing the entire document
                result = self.database.animals.update_one(query, {"$set": data})
                return result.modified_count
            else:
                return 0
        except Exception as e:
            print("Error updating documents:", e)
            return 0
        
    # Create method to implement the D in CRUD.
    def delete(self, query):
        try:
            if query:
                # Delete the first record matching the query
                result = self.database.animals.delete_one(query)
                return result.deleted_count
            else:
                return 0
        except Exception as e:
            print("Error deleting documents:", e)
            return 0
