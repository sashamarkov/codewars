package codewars;
​
public final class PeanoNumbers {
  interface Peano {
    final class Zero implements Peano {
      static Zero INSTANCE = new Zero();
      private Zero() {}
    }
​
    final class Succ implements Peano {
      final Peano peano;
      Succ(Peano peano) {
        this.peano = peano;
      }
    }
  }
​
  enum Ordering {GT, LT, EQ}
​
  static Peano add(Peano a, Peano b) {
      if (a instanceof Peano.Zero) return b;
      Peano.Succ s = (Peano.Succ) a;
      return new Peano.Succ(add(s.peano, b));
  }
​
  static Peano sub(Peano a, Peano b) {
      if (b instanceof Peano.Zero) return a;
      if (a instanceof Peano.Zero) throw new ArithmeticException("negative number");
      Peano.Succ sa = (Peano.Succ) a;
      Peano.Succ sb = (Peano.Succ) b;
      return sub(sa.peano, sb.peano);
  }
  
  static Peano mul(Peano a, Peano b) {
      if (a instanceof Peano.Zero || b instanceof Peano.Zero) return Peano.Zero.INSTANCE;
      Peano.Succ sa = (Peano.Succ) a;
      return add(b, mul(sa.peano, b));
  }
​
  static Peano div(Peano a, Peano b) {
      if (b instanceof Peano.Zero) throw new ArithmeticException("divide by 0");
      if (compare(a, b) == Ordering.LT) return Peano.Zero.INSTANCE;
      return new Peano.Succ(div(sub(a, b), b));
  }
  