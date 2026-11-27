from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

# P: Parameter
# R: Return
type Fn[P, R] = Callable[[P], R]


@dataclass(frozen=True)
class Reader[C, O]:
    """
    - C: Config
    - O: Output of stored function
    """
    config: C
    fn: Fn[C, O]

    def flat_map[O2](self, fn: Fn[O, Reader[C, O2]]) -> Reader[C, O2]:
        return Reader(self.config, fn(self.run()).run())

    def flatten[O2](self: Reader[C, Fn[C, Reader[C, O2]]]) -> Reader[C, O2]:
        return Reader(self.config, self.run())

    def inspect(self, fn: Fn[O, object]) -> Reader[C, O]:
        fn(self.run())
        return Reader(self.config, self.run())

    def map[O2](self, fn: Fn[O, O2]) -> Reader[C, O2]:
        return Reader(self.config, fn(self.run()))

    def map_config[C2](self, config: C2) -> Reader[C2, O]:
        return Reader(config, self.fn)

    def run(self) -> O:
        return self.fn(self.config)
