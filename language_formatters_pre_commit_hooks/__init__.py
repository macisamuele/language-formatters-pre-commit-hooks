from importlib import metadata

__version__ = metadata.version("language_formatters_pre_commit_hooks")


def _get_default_version(tool_name: str) -> str:  # pragma: no cover
    """
    Read tool_name default version.
    The method is intended to be used only from language_formatters_pre_commit_hooks modules
    """
    version_file = f"{tool_name}.version"
    try:
        for file in metadata.files("language_formatters_pre_commit_hooks") or ():
            if file.name == version_file:
                return file.read_text().strip()

        raise RuntimeError(f"Default version for {tool_name} is not found")
    except:  # noqa: E722 (allow usage of bare 'except')  # pragma: no cover
        raise RuntimeError(f"No default version found for {tool_name}") from None
