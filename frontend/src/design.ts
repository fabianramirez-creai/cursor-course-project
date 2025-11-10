export interface MockupAnalysis {
    components: ComponentMeta[];
    layout: LayoutStructure;
    assets: AssetMap;
    interactions: InteractionFlow[];
  }
  
  interface ComponentMeta {
    type: 'button' | 'input' | 'card' | 'navigation';
    properties: Record<string, any>;
    position: Position;
    styling: StyleProperties;
  }