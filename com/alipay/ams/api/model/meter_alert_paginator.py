import json




class MeterAlertPaginator:
    def __init__(self):
        
        self.__total_items = None  # type: int
        self.__current_page = None  # type: int
        self.__page_size = None  # type: int
        

    @property
    def total_items(self):
        """Gets the total_items of this MeterAlertPaginator.
        
        """
        return self.__total_items

    @total_items.setter
    def total_items(self, value):
        self.__total_items = value
    @property
    def current_page(self):
        """Gets the current_page of this MeterAlertPaginator.
        
        """
        return self.__current_page

    @current_page.setter
    def current_page(self, value):
        self.__current_page = value
    @property
    def page_size(self):
        """Gets the page_size of this MeterAlertPaginator.
        
        """
        return self.__page_size

    @page_size.setter
    def page_size(self, value):
        self.__page_size = value


    

    def to_ams_dict(self):
        params = dict()
        if hasattr(self, "total_items") and self.total_items is not None:
            params['totalItems'] = self.total_items
        if hasattr(self, "current_page") and self.current_page is not None:
            params['currentPage'] = self.current_page
        if hasattr(self, "page_size") and self.page_size is not None:
            params['pageSize'] = self.page_size
        return params


    def parse_rsp_body(self, response_body):
        if isinstance(response_body, str): 
            response_body = json.loads(response_body)
        if 'totalItems' in response_body:
            self.__total_items = response_body['totalItems']
        if 'currentPage' in response_body:
            self.__current_page = response_body['currentPage']
        if 'pageSize' in response_body:
            self.__page_size = response_body['pageSize']
