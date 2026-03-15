# helpers
def not_null(string):
    string = string + ' NOT NULL'
    return string

def defaulter(string, val):
    string = string + f'  DEFAULT {val}'
    return string


# Fields
class CharField():
    def __init__(self,max_length=50,default=None,null=True):
        self.max_length = max_length
        self.default = default
        self.null = null
        
    def get_query(self):
        self.q = f"VARCHAR({self.max_length})"
        if not self.null:
            self.q = not_null(self.q)
        if self.default is not None:
            self.q = defaulter(self.q,self.default)
        return self.q
    
    
class IntegerField():
    def __init__(self,default=None,null=True):
        self.default = default
        self.null = null
    
    def get_query(self):
        self.q = f"INTEGER"
        if not self.null:
            self.q = not_null(self.q)
        if self.default:
            self.q = defaulter(self.q,self.default)
        return self.q
