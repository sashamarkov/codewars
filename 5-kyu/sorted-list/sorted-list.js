function SortedList() {
  this.length = 0;
  this._items = [];
}
​
SortedList.prototype.add = function(val) {
  let lo = 0;
  let hi = this._items.length;
  while (lo < hi) {
    const mid = (lo + hi) >>> 1;
    if(this._items[mid] <= val) {
      lo = mid + 1;
    } else {
      hi = mid;
    }
  }
  this._items.splice(lo, 0, val);
  this.length += 1;
}
​
SortedList.prototype.get = function(i) {
  return this._items[i];
}