import unittest
from htmlnode import HTMLNode, LeafNode

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(props={
                        "href": "https://www.google.com",
                        "target": "_blank",
                        })
        self.assertEqual(node.props_to_html(), ' href="https://www.google.com" target="_blank"')
    
    def test_repr(self):
        node = HTMLNode(tag="a", value="Google", props={"href": "https://www.google.com"})
        expected_repr = "HTMLNode(tag=a, value=Google, children=None, props={'href': 'https://www.google.com'})"
        self.assertEqual(repr(node), expected_repr)

    def test_repr_with_children(self):
        node = HTMLNode(tag="span", value="Child", props={"class": "child"})
        node2 = HTMLNode(tag="div", value=None, children=node, props={"id": "parent"})
        self.assertNotEqual(repr(node), repr(node2))
    
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
    
    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Google", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Google</a>')


if __name__ == "__main__":
    unittest.main()