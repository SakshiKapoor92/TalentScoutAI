from backend.config.scoring_config import *


class ScoreCalculator:

    @staticmethod
    def total(

        role,

        mandatory,

        preferred,

        experience,

        education,

        location,

        bonus=0

    ):

        return round(

            role
            + mandatory
            + preferred
            + experience
            + education
            + location
            + bonus,

            2

        )