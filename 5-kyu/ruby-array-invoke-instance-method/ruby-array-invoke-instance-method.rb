class Array
  def invoke(name, *args, &block)
    t = block ? select(&block) : self
    t.map{ |item| item.send(name, * args) }
  end
end