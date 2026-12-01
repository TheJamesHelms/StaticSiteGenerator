import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        expected_string =  ' href="https://www.google.com" target="_blank"'
        test_props = {
            "href": "https://www.google.com",
            "target": "_blank",
        }
        html_node1 = HTMLNode(props=test_props)
        props_string = html_node1.props_to_html()
        self.assertEqual(props_string,expected_string)

    def test_empty(self):
        html_node1 = HTMLNode()
        self.assertEqual(html_node1.tag,None)
        self.assertEqual(html_node1.value,None)
        self.assertEqual(html_node1.children,None)
        self.assertEqual(html_node1.props,None)

    def test_to_html(self):
        html_node1 = HTMLNode()
        with self.assertRaises(NotImplementedError):
            html_node1.to_html()
