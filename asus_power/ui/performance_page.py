"""实时状态、模式联动和共享草稿的功耗与风扇页面。"""
from ..i18n import tr
from .combination_editor import CombinationEditor
from .cooling_page import CoolingPage
from .gtk import Adw
from .mode_settings import ModeSettings
from .widgets import box


class PerformancePages:
    def __init__(self, controller):
        self.editor = CombinationEditor(controller)
        header = box()
        header.add_css_class('dashboard-draft-header')
        header.append(self.editor.header)
        self.draft_header = Adw.Clamp(child=header, maximum_size=840, tightening_threshold=620)
        telemetry, rules = box(), box()
        self.cooling = CoolingPage(controller, telemetry)
        self.modes = ModeSettings(controller, rules)
        self.pages = [
            ('live', tr('performance.live'), telemetry),
            ('modes', tr('performance.modes'), rules),
            ('power', tr('performance.power'), self.editor.power_page),
            ('fans', tr('performance.fans'), self.editor.fans_page),
        ]
        controller.stack.connect('notify::visible-child-name', self.update_header)
        self.update_header(controller.stack)

    def update_header(self, stack, *_):
        self.draft_header.set_visible(stack.get_visible_child_name() in ('power', 'fans'))

    def ready(self, caps):
        self.cooling.ready(caps)
        self.modes.ready(caps)
        self.editor.populate(caps)

    def refresh(self, state):
        self.cooling.refresh(state)
        self.modes.refresh(state)
        self.editor.refresh(state)
