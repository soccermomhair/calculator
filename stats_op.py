# import numpy as np
# import stats_op
# import scipy
import statistics as stats


class Statistics:

    def __init__(self, numbers):
        """Initialize with a list of numbers and calculate all statistics"""
        self._numbers = numbers
        self._mean = None
        self.median = None
        self._mode = None
        self._std_dev = None
        self._variance = None
        self._calculate_all()

    def _calculate_all(self):
        """Private method to calculate all statistics"""
        self._calculate_mean()
        self._calculate_median()
        self._calculate_mode()
        self._calculate_variance()
        self._calculate_std_dev()

    def _calculate_mean(self):
        self._mean = sum(self._numbers) / len(self._numbers)

    def _calculate_median(self):
        self._median = stats.median(self._numbers)

    def _calculate_mode(self):
        try:
            self._mode = stats.mode(self._numbers)
        except stats.StatisticsError:
            self._mode = "No unique mode"

    def _calculate_variance(self):
        self._variance = stats.variance(self._numbers)

    def _calculate_std_dev(self):
        self._std_dev = stats.stdev(self._numbers)

    # Getter methods
    def get_mean(self):
        return self._mean

    def get_median(self):
        return self._median

    def get_mode(self):
        return self._mode

    def get_std_dev(self):
        return self._std_dev

    def get_variance(self):
        return self._variance

    def get_numbers(self):
        return self._numbers

    # Setter method
    def set_numbers(self, numbers):
        """Update the list and recalculate all statistics"""
        self._numbers = numbers
        self._calculate_all()



