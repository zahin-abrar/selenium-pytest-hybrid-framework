from configparser import ConfigParser


def read_configuration(category, key):
    """
        Reads configuration values from config.ini file.

        Parameters:
            category (str): Section name in config file.
                            Example: "basic info"
            key (str): Key name inside the section.
                       Example: "browser"

        Returns:
            str: Value corresponding to the given section and key.

        Purpose:
        This function centralizes configuration access so that:
        - environment values are not hardcoded
        - tests remain environment-independent
        - browser/URL can be changed without modifying code

        Example usage:
            read_configuration("basic info", "browser")
    """
    # Create parser object
    config = ConfigParser()
    # Load configuration file from project directory
    config.read("configurations/config.ini")
    # Retrieve requested value
    return config.get(category, key)