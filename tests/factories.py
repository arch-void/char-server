import factory.fuzzy
from factory.django import DjangoModelFactory

from apps.chars.models import Agent


class AgentFactory(DjangoModelFactory):
    class Meta:
        model = Agent

    name = factory.Faker("name")
    simulation = factory.SubFactory("tests.factories.SimulationFactory")
