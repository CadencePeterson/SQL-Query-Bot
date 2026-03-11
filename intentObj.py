class Intent:
    def __init__(self):
        self.action = "SELECT"  # what the user wants to happen
        self.entity = None     # the focus, column, or row we will be in
        self.columns = []
        
        self.limit = None   # time range for extraction
        self.sort = None    # if we want to sort by a column
        self.sort_column = None
        
        self.filters = []
        self.group_by = None
        self.time_filter = None # if a range is given
        
        
    def set_entity(self, entity):
        self.entity = entity
        
    def set_limit(self, limit):
        self.limit = limit
        
    def set_sort(self, column, direction):
        self.sort = direction
        self.sort_column = column 
        
    def set_time_filter(self, dateTime):
        self.time_filter = dateTime
        
    # basic print statement
    def __str__(self):
        return (
            "\n Intent: \n" 
            f"Action: {self.action}\n"
            f"Entity: {self.entity}\n"
            f"Columns: {self.columns}\n"
            f"Limit: {self.limit}\n"
            f"Sort: {self.sort}\n"
            f"Sort Column: {self.sort_column}\n"
            f"Time Filter: {self.time_filter}\n"
            f"Filters: {self.filters}\n"
            f"Group By: {self.group_by}\n"
        )