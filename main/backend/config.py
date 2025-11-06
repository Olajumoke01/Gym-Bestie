# config.py
#!/usr/bin/python
from configparser import ConfigParser
import os


def config(filename='database.ini', section='postgresql'):
    # create a parser
    parser = ConfigParser()
    
    # get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # prefer an explicit path next to this module, but accept common alternatives
    candidate_paths = [
        os.path.join(script_dir, filename),               # main/backend/<filename>
        os.path.join(script_dir, '..', filename),         # main/<filename>
        os.path.join(script_dir, '..', 'tests', filename),# main/tests/<filename>
        filename                                         # as-given (absolute or cwd-relative)
    ]

    # read the first existing config file we find
    found = False
    for p in candidate_paths:
        p = os.path.abspath(p)
        if os.path.exists(p):
            parser.read(p)
            found = True
            break

    if not found:
        # let ConfigParser try to read the original filename (may raise later)
        parser.read(filename)

    # get section, default to postgresql
    db = {}
    if parser.has_section(section):
        params = parser.items(section)
        for param in params:
            db[param[0]] = param[1]
    else:
        raise Exception('Section {0} not found in the {1} file'.format(section, filename))

    return db