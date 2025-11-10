export interface MockupAnalysis {
    components: ComponentMeta[];
    layout: LayoutStructure;
    assets: AssetMap;
    interactions: InteractionFlow[];
  }
  
  interface ComponentMeta {
    type: 'button' | 'input' | 'card' | 'navigation';
    properties: Record<string, unknown>;
    position: Position;
    styling: StyleProperties;
  }

  export interface LayoutStructure {
    sections: LayoutSection[];
    grid?: LayoutGrid;
    metadata?: Record<string, unknown>;
  }

  interface LayoutSection {
    id: string;
    title?: string;
    components: LayoutComponentReference[];
  }

  interface LayoutComponentReference {
    componentId: string;
    position: Position;
  }

  interface LayoutGrid {
    columns: number;
    rows?: number;
    gutter?: number;
  }

  type AssetMap = Record<string, AssetMeta>;

  interface AssetMeta {
    url: string;
    type: 'image' | 'icon' | 'video' | 'font';
    description?: string;
    size?: {
      width: number;
      height: number;
    };
  }

  interface InteractionFlow {
    sourceId: string;
    targetId: string;
    event: string;
    description?: string;
    steps?: string[];
  }

  interface Position {
    x: number;
    y: number;
    width: number;
    height: number;
    zIndex?: number;
  }

  type StyleProperties = Record<string, string | number | undefined>;