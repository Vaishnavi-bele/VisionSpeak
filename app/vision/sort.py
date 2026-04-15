# app/vision/sort.py

import numpy as np


class Sort:
    def __init__(self):
        self.next_id = 0
        self.objects = {}

    def update(self, detections):
        """
        detections: [[x1,y1,x2,y2,conf], ...]
        returns: [[x1,y1,x2,y2,id], ...]
        """

        results = []

        for det in detections:
            x1, y1, x2, y2, _ = det

            obj_id = self.next_id
            self.next_id += 1

            results.append([x1, y1, x2, y2, obj_id])

        return np.array(results)