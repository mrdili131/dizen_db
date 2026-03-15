# This is a basic syntaxt script for dizen_db
# This ORM can only create table
# if you run script again, it will delete table


from dizen_db import models


# Example table
class Human(models.Model):
    name = models.CharField(max_length=20,default="null name",null=False)
    age = models.IntegerField(default=1,null=False)
    description = models.CharField(max_length=50)


# CharField = VARCHAR / String
# IntegerField = INTEGER / Int


# After creting table remove model
# If you don't, it will DROP TABLE
models.create_table([Human])