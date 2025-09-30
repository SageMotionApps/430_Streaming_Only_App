from sage.base_app import BaseApp


class Core(BaseApp):
    def __init__(self, my_sage):
        BaseApp.__init__(self, my_sage, __file__)

    def check_status(self):
        sensors_count = self.get_sensors_count()
        self.info["sensors"] = ["Sensor {}".format(i + 1) for i in range(sensors_count)]
        if sensors_count > 0:
            return True, ""
        return (
            False,
            "No sensors are connceted, please connect at least one sensor and try again.",
        )

    def run_in_loop(self):
        data = self.my_sage.get_next_data()
        self.my_sage.send_stream_data(data)
        return True
