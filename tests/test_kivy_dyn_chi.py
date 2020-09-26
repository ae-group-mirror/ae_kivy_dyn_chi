""" test ae.kivy_dyn_chi portion. """
import pytest
from unittest.mock import MagicMock

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.dropdown import DropDown
from kivy.uix.popup import Popup
from kivy.uix.widget import Widget

from ae.kivy_dyn_chi import DynamicChildrenBehavior


class DynBoxTest(DynamicChildrenBehavior, BoxLayout):
    """ test class with BoxLayout """
    def get_super(self):
        """ test super() """
        return super()


class DynDropTest(DynamicChildrenBehavior, DropDown):
    """ test class with DropDown """
    def get_super(self):
        """ test super() """
        return super()


class DynPopTest(DynamicChildrenBehavior, Popup):
    """ test class with Popup """
    def get_super(self):
        """ test super() """
        return super()


def test_declaration():
    """ test if class exists """
    assert DynamicChildrenBehavior


SKIP_EXPRESSION = "'CI_PROJECT_ID' in os.environ"
skip_gitlab_ci = pytest.mark.skipif(SKIP_EXPRESSION, reason="headless gitlab CI python 3.6 image lacks window system")


@skip_gitlab_ci
class TestContainerProperty:
    def test_init_box(self):
        con = DynBoxTest()
        s = con.get_super()
        print(s)
        print("DynBox:  self has container", hasattr(con, 'container'))
        print("DynBox: super has container", hasattr(s, 'container'))

    def test_init_drop(self):
        con = DynDropTest()
        s = con.get_super()
        print(s)
        print("DynDrop:  self has container", hasattr(con, 'container'))
        print("DynDrop: super has container", hasattr(s, 'container'))

    def test_init_pop(self):
        con = DynPopTest()
        s = con.get_super()
        print(s)
        print("DynPop:  self has container", hasattr(con, 'container'))
        print("DynPop: super has container", hasattr(s, 'container'))


@skip_gitlab_ci
class TestRefresh:
    def test_mocked_refresh(self):
        con = DynBoxTest()
        con.child_data_maps = [dict(cls=Widget, attributes=dict(test_attr='tst_att_val')),
                               dict(cls='Widget')]

        con.refresh_child_data_widgets()

        assert con._map_children
        assert con.container.children

        child = con._map_children[0]
        assert child in con.container.children
        assert child.child_index == 0
        assert child.test_attr == 'tst_att_val'

    def test_remove_children(self):
        con = DynBoxTest()
        con._map_children = [MagicMock()]
        con.refresh_child_data_widgets()
        assert not con._map_children
