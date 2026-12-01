class HTMLNode():
    def __init__(self,tag=None, value=None ,children=None ,props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self):
        if not self.props:
            return ""
        return_string = ""
        for entry in self.props:
            return_string += f' {entry}="{self.props[entry]}"'
        return return_string

    def __repr__(self):
        return f"HTML Node: \n\ttag: {self.tag}\n\tvalue: {self.value}\n\tchildren: {self.children}\n\tprops: {self.props}"
