import logging

from controller import api_rest

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    api_rest.app.run(debug=True)

