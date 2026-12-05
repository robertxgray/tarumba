# Copyright: (c) 2023, Félix Medrano
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"Tarumba's data classes"

from gettext import gettext as _


class Base:
    "Base data class"

    def __init__(self):
        """
        Initialize the dictionary.
        """

        self.dictionary = None

    def get(self, key):
        """
        Returns a configuration value.

        :param key: Configuration key
        :return: Configuration value
        :raises KeyError: The configuration key is invalid
        """

        if key not in self.dictionary:
            raise KeyError(_("invalid configuration key: %(key)s") % {"key": key})
        return self.dictionary.get(key)

    def put(self, key, value):
        """
        Updates a configuration value.

        :param key: Configuration key
        :param value: Configuration value
        :raises KeyError: The configuration key is invalid
        """

        if key not in self.dictionary:
            raise KeyError(_("invalid configuration key: %(key)s") % {"key": key})
        self.dictionary[key] = value

    def __str__(self):
        """
        Returns a string representation of the data with secrets redacted.

        :return: String
        """

        redacted = self.dictionary.copy()
        for key in redacted:
            if key.lower() in ("password", "passphrase", "secret", "token"):
                redacted[key] = "<redacted>" if redacted[key] is not None else None
        return str(redacted)


class ListArgs(Base):
    "Arguments used when listing files"

    def __init__(self):
        """
        Initialize the dictionary.
        """

        super().__init__()
        self.dictionary = {
            "archive": None,
            "columns": None,
            "files": None,
            "backend": None,
            "occurrence": None,
            "output": None,
            "password": None,
        }


class AddArgs(Base):
    "Arguments used when adding files"

    def __init__(self):
        """
        Initialize the dictionary.
        """

        super().__init__()
        self.dictionary = {
            "archive": None,
            "contents": None,
            "files": None,
            "backend": None,
            "level": None,
            "overwrite": None,
            "preserve_owner": None,
            "password": None,
            "path": None,
            "tmp_dir": None,
        }


class ExtractArgs(Base):
    "Arguments used when extracting files"

    def __init__(self):
        """
        Initialize the dictionary.
        """

        super().__init__()
        self.dictionary = {
            "archive": None,
            "contents": None,
            "create_folder": None,
            "destination": None,
            "files": None,
            "backend": None,
            "occurrence": None,
            "overwrite": None,
            "password": None,
            "path": None,
            "stat_folders": None,
            "tmp_dir": None,
        }


class DeleteArgs(Base):
    "Arguments used when deleting files"

    def __init__(self):
        """
        Initialize the dictionary.
        """

        super().__init__()
        self.dictionary = {"archive": None, "backend": None, "files": None, "occurrence": None, "password": None}


class RenameArgs(Base):
    "Arguments used when renaming files"

    def __init__(self):
        """
        Initialize the dictionary.
        """

        super().__init__()
        self.dictionary = {"archive": None, "backend": None, "files": None, "occurrence": None, "password": None}


class TestArgs(Base):
    "Arguments used when testing files"

    def __init__(self):
        """
        Initialize the dictionary.
        """

        super().__init__()
        self.dictionary = {"archive": None, "backend": None, "files": None, "occurrence": None, "password": None}
