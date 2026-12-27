from enum import Enum
from os import environ
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from codeallybasic.DynamicConfiguration import DynamicConfiguration, ValueDescription


class Mode(Enum):
    FIRST = 1
    SECOND = 2


class TestNativeDefaults(TestCase):

    def testCreateUpdateAndReopen(self):
        with TemporaryDirectory() as directory, patch.dict(environ, {'XDG_CONFIG_HOME': directory}):
            folder = Path(directory) / 'output files'
            settings = {
                'folder': ValueDescription(defaultValue=folder, deserializer=Path),
                'count': ValueDescription(defaultValue=0, deserializer=int),
                'enabled': ValueDescription(defaultValue=False),
                'labels': ValueDescription(defaultValue=['a', 'b'], isStringList=True),
                'byName': ValueDescription(defaultValue=Mode.FIRST, enumUseName=True),
                'byValue': ValueDescription(defaultValue=Mode.FIRST, enumUseValue=True),
                'savedName': ValueDescription(defaultValue='FIRST', enumUseName=True),
            }
            config = DynamicConfiguration('example', 'settings.ini', {'options': settings})
            self.assertEqual(folder, config.folder)
            self.assertEqual(0, config.count)
            self.assertEqual('False', config.enabled)
            self.assertEqual(['a', 'b'], config.labels)
            self.assertEqual('FIRST', config.byName)
            self.assertEqual('1', config.byValue)
            self.assertEqual('FIRST', config.savedName)

            config.folder = folder / 'updated'
            config.byValue = Mode.SECOND
            settings['added'] = ValueDescription(defaultValue=1.5, deserializer=float)
            reopened = DynamicConfiguration('example', 'settings.ini', {'options': settings})
            self.assertEqual(folder / 'updated', reopened.folder)
            self.assertEqual('2', reopened.byValue)
            self.assertEqual(1.5, reopened.added)
